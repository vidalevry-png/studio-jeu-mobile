import base64
import io
import json
import os
import re
from collections import deque
from datetime import datetime

from openai import OpenAI
from PIL import Image, ImageDraw, ImageFont

client = OpenAI(max_retries=0, api_key=os.environ.get("OPENAI_API_KEY"))

ART_BIBLE_PATH = "docs/ART_BIBLE.md"
MANIFEST_PATH = "docs/art_manifest.json"
SPRITES_DIR = "assets/sprites"
PREVIEW_PATH = "docs/art_sheet_preview.png"
REPORT_PATH = "docs/art_qa_report.md"

IMAGE_MODEL_ENV = (os.environ.get("OPENAI_IMAGE_MODEL") or "auto").strip()
VISION_MODEL_ENV = (os.environ.get("OPENAI_VISION_MODEL") or "auto").strip()
REASONING_EFFORT = (os.environ.get("OPENAI_REASONING_EFFORT") or "high").strip().lower()
IMAGE_QUALITY = (os.environ.get("ART_IMAGE_QUALITY") or "medium").strip().lower()
MAX_IMAGES_PER_RUN = int(os.environ.get("ART_MAX_IMAGES") or "8")
LOCK_SCORE = float(os.environ.get("ART_LOCK_SCORE") or "8.5")
MAX_ATTEMPTS = int(os.environ.get("ART_MAX_ATTEMPTS") or "4")
FORCE_REGEN = (os.environ.get("ART_FORCE_REGEN") or "").strip().lower()

IMAGE_PREFERENCE = [
    "gpt-image-1.5",
    "gpt-image-1",
    "gpt-image-1-mini",
    "dall-e-3",
]

VISION_PREFERENCE = [
    "gpt-6.3-astra",
    "gpt-5.6-terra",
    "gpt-5.6-sol",
    "gpt-5.6-luna",
    "gpt-5.5-pro",
    "gpt-5.5",
    "gpt-5.4-pro",
    "gpt-5.4",
    "gpt-5.2",
    "gpt-5.1",
    "o4-mini",
    "o3",
    "gpt-4.1",
    "gpt-4o",
]

EXCLUDED_VISION_TOKENS = (
    "audio", "realtime", "transcribe", "tts", "whisper", "dall-e",
    "image", "embedding", "moderation", "sora", "search", "davinci",
    "babbage", "omni", "codex", "instruct", "preview-2024", "nano",
    "healthcare",
)


def _read_text(path, default=""):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def _load_manifest():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_manifest(data):
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _list_model_ids():
    try:
        return sorted({m.id for m in client.models.list().data})
    except Exception as e:
        print(f"Impossible de lister les modèles OpenAI : {type(e).__name__}")
        return []


def _pick_image_model(all_ids):
    if IMAGE_MODEL_ENV and IMAGE_MODEL_ENV.lower() != "auto":
        if not all_ids or IMAGE_MODEL_ENV in all_ids:
            return IMAGE_MODEL_ENV
    for pref in IMAGE_PREFERENCE:
        if pref in all_ids:
            return pref
        matches = sorted([m for m in all_ids if m.startswith(pref + "-")], reverse=True)
        if matches:
            return matches[0]
    any_gpt_img = sorted([m for m in all_ids if "gpt-image" in m.lower()], reverse=True)
    if any_gpt_img:
        return any_gpt_img[0]
    return "gpt-image-1"


def _pick_vision_cascade(all_ids):
    clean = [
        mid for mid in all_ids
        if not any(tok in mid.lower() for tok in EXCLUDED_VISION_TOKENS)
        and re.match(r"^(gpt-[56]|gpt-4\.1|gpt-4o|o[34])", mid.lower())
    ]
    clean_sorted = sorted(set(clean), reverse=True)
    ordered = []
    seen = set()

    def add(m):
        if m and m not in seen:
            seen.add(m)
            ordered.append(m)

    if VISION_MODEL_ENV and VISION_MODEL_ENV.lower() != "auto":
        if not clean_sorted or VISION_MODEL_ENV in clean_sorted:
            add(VISION_MODEL_ENV)

    for pref in VISION_PREFERENCE:
        if pref in clean_sorted:
            add(pref)
        else:
            matches = [m for m in clean_sorted if m.startswith(pref + "-")]
            if matches:
                add(matches[0])

    for fallback in ("gpt-5.2", "o4-mini", "gpt-4.1", "gpt-4o"):
        add(fallback)

    return ordered[:6]


def _is_reasoning_model(model_name):
    m = model_name.strip().lower()
    return bool(re.match(r"^(o[134]|gpt-[56])", m)) and not m.startswith("o1-mini")


def _strip_solid_background(rgba_img, tolerance=30):
    """Retire un fond uni depuis les bords par flood-fill BFS si l'image n'a pas d'alpha."""
    work = rgba_img.copy()
    w, h = work.size
    if max(w, h) > 512:
        ratio = 512.0 / max(w, h)
        work = work.resize((int(round(w * ratio)), int(round(h * ratio))), Image.Resampling.LANCZOS)
        w, h = work.size

    px = work.load()
    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    bg_r = sum(c[0] for c in corners) / 4.0
    bg_g = sum(c[1] for c in corners) / 4.0
    bg_b = sum(c[2] for c in corners) / 4.0

    def is_bg(rgba):
        return (
            abs(rgba[0] - bg_r) <= tolerance
            and abs(rgba[1] - bg_g) <= tolerance
            and abs(rgba[2] - bg_b) <= tolerance
        )

    visited = bytearray(w * h)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            idx = y * w + x
            if not visited[idx] and is_bg(px[x, y]):
                visited[idx] = 1
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            idx = y * w + x
            if not visited[idx] and is_bg(px[x, y]):
                visited[idx] = 1
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        px[cx, cy] = (0, 0, 0, 0)
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                nidx = ny * w + nx
                if not visited[nidx] and is_bg(px[nx, ny]):
                    visited[nidx] = 1
                    q.append((nx, ny))

    return work


def normalize_sprite(raw_bytes, asset_cfg):
    """Normalise en PNG RGBA centré/auto-croppé, ou en fond vertical opaque."""
    img = Image.open(io.BytesIO(raw_bytes))
    kind = asset_cfg.get("kind", "sprite")

    if kind == "background":
        img = img.convert("RGB")
        tw = int(asset_cfg.get("width", 540))
        th = int(asset_cfg.get("height", 960))
        target_ratio = tw / float(th)
        src_ratio = img.width / float(img.height)
        if src_ratio > target_ratio:
            new_w = int(round(img.height * target_ratio))
            left = (img.width - new_w) // 2
            img = img.crop((left, 0, left + new_w, img.height))
        else:
            new_h = int(round(img.width / target_ratio))
            top = (img.height - new_h) // 2
            img = img.crop((0, top, img.width, top + new_h))
        return img.resize((tw, th), Image.Resampling.LANCZOS)

    rgba = img.convert("RGBA")
    alpha_min, _ = rgba.getchannel("A").getextrema()
    if alpha_min >= 245:
        print(f"  -> Alpha opaque détecté pour {asset_cfg['id']}, flood-fill fond...")
        rgba = _strip_solid_background(rgba, tolerance=30)

    alpha = rgba.getchannel("A")
    mask = alpha.point(lambda a: 255 if a > 18 else 0)
    bbox = mask.getbbox()
    if bbox:
        rgba = rgba.crop(bbox)

    out_size = int(asset_cfg.get("size", 160))
    pad_ratio = float(asset_cfg.get("pad_ratio", 0.05))
    inner = max(16, int(round(out_size * (1.0 - 2.0 * pad_ratio))))

    w, h = rgba.size
    if w == 0 or h == 0:
        return Image.new("RGBA", (out_size, out_size), (0, 0, 0, 0))

    scale = min(inner / float(w), inner / float(h))
    nw = max(1, int(round(w * scale)))
    nh = max(1, int(round(h * scale)))
    resized = rgba.resize((nw, nh), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (out_size, out_size), (0, 0, 0, 0))
    ox = (out_size - nw) // 2
    oy = (out_size - nh) // 2
    canvas.paste(resized, (ox, oy), resized)
    return canvas


def _build_prompt(art_bible, asset_cfg, model_name):
    parts = [
        art_bible.strip(),
        f"ASSET ID: {asset_cfg['id']} | TYPE: {asset_cfg.get('kind', 'sprite')}",
        asset_cfg["prompt"].strip(),
    ]
    if asset_cfg.get("kind") != "background":
        if model_name.startswith("gpt-image"):
            parts.append(
                "STRICT: Pure transparent background, centered single isolated cel-shaded street-pop game asset, "
                "thick crisp dark ink contour (#0D0D12), zero ground shadow outside object bounds, zero extra UI card/frame, zero watermark."
            )
        else:
            parts.append(
                "STRICT: Isolated single cel-shaded street-pop game asset centered on a completely flat solid dark slate background (#101522), "
                "thick crisp dark ink contour (#0D0D12), zero drop shadow outside object bounds, zero frame, zero watermark."
            )
    critique = (asset_cfg.get("last_critique") or "").strip()
    if critique:
        parts.append(f"CORRECTION OBLIGATOIRE SUITE À L'AUDIT PRÉCÉDENT : {critique}")
    return "\n\n".join(parts)


def _generate_image_bytes(model_name, prompt, asset_cfg):
    is_bg = asset_cfg.get("kind") == "background"
    if model_name.startswith("gpt-image"):
        quality = IMAGE_QUALITY if IMAGE_QUALITY in ("low", "medium", "high", "auto") else "medium"
        kwargs = {
            "model": model_name,
            "prompt": prompt,
            "size": "1024x1536" if is_bg else "1024x1024",
            "quality": quality,
        }
        if not is_bg:
            kwargs["background"] = "transparent"
            kwargs["output_format"] = "png"
    else:
        kwargs = {
            "model": model_name,
            "prompt": prompt,
            "size": "1024x1792" if is_bg else "1024x1024",
            "response_format": "b64_json",
        }
        if model_name == "dall-e-3":
            kwargs["quality"] = "hd" if IMAGE_QUALITY == "high" else "standard"

    resp = client.images.generate(**kwargs)
    b64 = resp.data[0].b64_json
    if not b64:
        raise RuntimeError(f"Aucune donnée b64_json retournée par {model_name}.")
    return base64.b64decode(b64)


def _load_font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def build_contact_sheet(manifest):
    """Assemble tous les sprites sur fond acier/halftone Street-Pop (128 px + taille jeu 48 px)."""
    assets = manifest.get("assets", [])
    cols = 4
    cell_w, cell_h = 264, 214
    rows = max(1, (len(assets) + cols - 1) // cols)
    pad = 24
    header_h = 68

    sheet_w = pad * 2 + cols * cell_w
    sheet_h = header_h + pad + rows * cell_h + pad
    sheet = Image.new("RGBA", (sheet_w, sheet_h), (16, 21, 34, 255))
    draw = ImageDraw.Draw(sheet)

    # Discret motif halftone sur le fond
    for hy in range(12, sheet_h, 24):
        for hx in range(12, sheet_w, 24):
            draw.ellipse([hx - 1, hy - 1, hx + 1, hy + 1], fill=(28, 36, 58, 255))

    title_font = _load_font(20)
    lbl_font = _load_font(14)
    small_font = _load_font(12)

    draw.text(
        (pad, 22),
        "SURGE Street-Pop — Planche Contact (128 px + Apercu jeu 48 px)",
        fill=(255, 214, 0, 255),
        font=title_font,
    )

    ref_tile = None
    ref_path = os.path.join(SPRITES_DIR, "tile_c3.png")
    if not os.path.exists(ref_path):
        ref_path = os.path.join(SPRITES_DIR, "tile_c2.png")
    if os.path.exists(ref_path):
        ref_tile = Image.open(ref_path).convert("RGBA")

    for idx, asset in enumerate(assets):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * cell_w + 6
        y0 = header_h + r * cell_h + 6
        x1 = x0 + cell_w - 12
        y1 = y0 + cell_h - 12

        locked = asset.get("locked", False)
        border_col = (184, 255, 46, 255) if locked else (70, 82, 114, 255)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=(23, 31, 51, 255), outline=border_col, width=3)

        fpath = os.path.join(SPRITES_DIR, asset["file"])
        if os.path.exists(fpath):
            sp = Image.open(fpath).convert("RGBA")
            if asset.get("kind") == "background":
                big = sp.copy()
                big.thumbnail((128, 128), Image.Resampling.LANCZOS)
                bx = x0 + 18 + (128 - big.width) // 2
                by = y0 + 16 + (128 - big.height) // 2
                sheet.paste(big, (bx, by))
                small = sp.copy()
                small.thumbnail((48, 48), Image.Resampling.LANCZOS)
                sheet.paste(small, (x0 + 178, y0 + 48))
            elif asset.get("kind") == "overlay" and ref_tile is not None:
                base_big = ref_tile.resize((128, 128), Image.Resampling.LANCZOS)
                over_big = sp.resize((128, 128), Image.Resampling.LANCZOS)
                base_big.alpha_composite(over_big)
                sheet.alpha_composite(base_big, (x0 + 18, y0 + 16))

                base_sm = ref_tile.resize((48, 48), Image.Resampling.LANCZOS)
                over_sm = sp.resize((48, 48), Image.Resampling.LANCZOS)
                base_sm.alpha_composite(over_sm)
                sheet.alpha_composite(base_sm, (x0 + 178, y0 + 48))
            else:
                big = sp.resize((128, 128), Image.Resampling.LANCZOS)
                sheet.alpha_composite(big, (x0 + 18, y0 + 16))
                sm = sp.resize((48, 48), Image.Resampling.LANCZOS)
                sheet.alpha_composite(sm, (x0 + 178, y0 + 48))
            draw.text((x0 + 182, y0 + 104), "48px", fill=(176, 188, 214, 255), font=small_font)
        else:
            draw.text((x0 + 68, y0 + 70), "MANQUANT", fill=(255, 79, 56, 255), font=lbl_font)

        aid = asset["id"]
        score = asset.get("last_score")
        att = asset.get("attempts", 0)
        status = "LOCK" if locked else "OPEN"
        sc_txt = f"{score:.1f}" if isinstance(score, (int, float)) else "-"
        draw.text((x0 + 14, y0 + 156), aid, fill=(245, 245, 240, 255), font=lbl_font)
        draw.text(
            (x0 + 14, y0 + 178),
            f"{status} | score={sc_txt} | essai={att}",
            fill=(184, 255, 46, 255) if locked else (176, 188, 214, 255),
            font=small_font,
        )

    os.makedirs(os.path.dirname(PREVIEW_PATH), exist_ok=True)
    sheet.convert("RGB").save(PREVIEW_PATH, optimize=True)
    return PREVIEW_PATH


def _parse_json_object(raw_text):
    cleaned = (raw_text or "").strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    if fence:
        cleaned = fence.group(1)
    else:
        s, e = cleaned.find("{"), cleaned.rfind("}")
        if s != -1 and e > s:
            cleaned = cleaned[s:e + 1]
    return json.loads(cleaned)


def run_vision_audit(all_ids, manifest, art_bible):
    if not os.path.exists(PREVIEW_PATH):
        return {}, "none", "Aperçu manquant."

    with open(PREVIEW_PATH, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    asset_list = "\n".join(
        f"- {a['id']} ({a.get('kind', 'sprite')}): {a.get('short_goal', '')}"
        for a in manifest.get("assets", [])
    )

    prompt = (
        "Tu es Directeur Artistique Street-Pop / Cel-Shading mobile senior, très exigeant.\n"
        "Voici la planche contact des sprites (128 px ET taille réelle 48 px sur fond #171F33).\n\n"
        f"## ART BIBLE ATTENDUE\n{art_bible[:2800]}\n\n"
        f"## ASSETS À NOTER\n{asset_list}\n\n"
        "Juge chaque asset sévèrement de 0 à 10 sur : cohérence Street-Pop / encre noire épaisse #0D0D12, "
        "lisibilité de la silhouette à 48 px, personnalité expressif/nerveux, distinction anti-daltonienne, "
        "propreté des bords (zéro résidu de fond, centre transparent sur overlays, LED visibles sur verrous, PAS d'aimant sur FREIN).\n"
        "Réponds UNIQUEMENT avec un objet JSON strict (aucun texte autour) :\n"
        "{\n"
        '  "global_note": "synthèse 2 lignes max sur l\'homogénéité Street-Pop du set",\n'
        '  "assets": {\n'
        '    "tile_c1": {"score": 7.5, "critique": "consigne concrète en 1 phrase pour régénération"},\n'
        '    "...": {"score": 8.6, "critique": ""}\n'
        "  }\n"
        "}"
    )

    cascade = _pick_vision_cascade(all_ids)
    last_err = None
    for model in cascade:
        kwargs = {
            "model": model,
            "instructions": "Directeur Artistique mobile strict. Réponds uniquement en JSON valide en français.",
            "input": [{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_url": f"data:image/png;base64,{b64}", "detail": "high"},
                ],
            }],
            "max_output_tokens": 6000,
        }
        if _is_reasoning_model(model):
            kwargs["reasoning"] = {"effort": REASONING_EFFORT}

        try:
            resp = client.responses.create(**kwargs)
            raw = (getattr(resp, "output_text", None) or "").strip()
            parsed = _parse_json_object(raw)
            return parsed, model, None
        except Exception as e:
            last_err = f"{model}: {type(e).__name__}"
            print(f"Fallback Vision Art : {last_err}")

    return {}, "failed", last_err


def main():
    os.makedirs(SPRITES_DIR, exist_ok=True)
    os.makedirs("docs", exist_ok=True)

    art_bible = _read_text(ART_BIBLE_PATH)
    manifest = _load_manifest()
    assets = manifest.get("assets", [])

    all_ids = _list_model_ids()
    img_model = _pick_image_model(all_ids)
    print(f"Modèle Image : {img_model} | quality={IMAGE_QUALITY} | max/run={MAX_IMAGES_PER_RUN}")

    force_set = set()
    if FORCE_REGEN == "all":
        force_set = {a["id"] for a in assets}
    elif FORCE_REGEN:
        force_set = {x.strip() for x in FORCE_REGEN.split(",") if x.strip()}

    if not 1 <= MAX_IMAGES_PER_RUN <= len(assets):
        raise ValueError("Nombre de visuels hors limites")
    if force_set - {a["id"] for a in assets}:
        raise ValueError("Identifiant de visuel inconnu")
    candidates = []
    for a in assets:
        aid = a["id"]
        fpath = os.path.join(SPRITES_DIR, a["file"])
        exists = os.path.exists(fpath)
        if aid in force_set:
            candidates.append((0, a))
        elif not force_set and (not exists or not a.get("locked", False)) and a.get("attempts", 0) < MAX_ATTEMPTS:
            candidates.append((1 if not exists else 2, a))

    candidates.sort(key=lambda pair: (pair[0], pair[1].get("last_score") or 0.0))
    selected = [pair[1] for pair in candidates[:MAX_IMAGES_PER_RUN]]

    generated_ids = []
    gen_errors = []

    for asset in selected:
        aid = asset["id"]
        fpath = os.path.join(SPRITES_DIR, asset["file"])
        prompt = _build_prompt(art_bible, dict(asset, last_critique="") if aid in force_set else asset, img_model)
        print(f"Génération [{aid}] (essai #{asset.get('attempts', 0) + 1})...")
        try:
            raw_bytes = _generate_image_bytes(img_model, prompt, asset)
            out_img = normalize_sprite(raw_bytes, asset)
            if asset.get("kind") == "background" and fpath.lower().endswith((".jpg", ".jpeg")):
                out_img.save(fpath, "JPEG", quality=84, optimize=True)
            else:
                out_img.save(fpath, "PNG", optimize=True)
            if aid in force_set:
                asset.update(locked=False, attempts=0, last_score=None, last_critique="")
            asset["attempts"] = asset.get("attempts", 0) + 1
            generated_ids.append(aid)
        except Exception as e:
            err_msg = f"{aid}: {type(e).__name__}"
            print(f"  ERREUR génération {err_msg}")
            gen_errors.append(err_msg)

    if selected and not generated_ids:
        raise RuntimeError("Aucune image générée. Vérifier le modèle et les droits API.")
    _save_manifest(manifest)
    build_contact_sheet(manifest)

    audit_data, vision_model, vision_err = run_vision_audit(all_ids, manifest, art_bible)
    scores_map = audit_data.get("assets", {}) if isinstance(audit_data, dict) else {}

    newly_locked = []
    for asset in assets:
        aid = asset["id"]
        fpath = os.path.join(SPRITES_DIR, asset["file"])
        if not os.path.exists(fpath):
            continue
        info = scores_map.get(aid)
        if isinstance(info, dict) and isinstance(info.get("score"), (int, float)):
            score = float(info["score"])
            critique = str(info.get("critique", "")).strip()
            asset["last_score"] = round(score, 1)
            asset["last_critique"] = critique
            if score >= LOCK_SCORE and not asset.get("locked", False):
                asset["locked"] = True
                newly_locked.append(aid)

    _save_manifest(manifest)
    build_contact_sheet(manifest)

    locked_count = sum(1 for a in assets if a.get("locked"))
    total_count = len(assets)
    missing_count = sum(1 for a in assets if not os.path.exists(os.path.join(SPRITES_DIR, a["file"])))
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    rows = [
        "| Asset | Statut | Essais | Score | Dernière critique |",
        "|---|---|---:|---:|---|",
    ]
    for a in assets:
        sc = f"{a['last_score']:.1f}" if isinstance(a.get("last_score"), (int, float)) else "-"
        st = "LOCK" if a.get("locked") else ("MANQUANT" if not os.path.exists(os.path.join(SPRITES_DIR, a["file"])) else "OPEN")
        crit = (a.get("last_critique") or "").replace("|", "/").replace("\n", " ")
        rows.append(f"| `{a['id']}` | {st} | {a.get('attempts', 0)} | {sc} | {crit} |")

    report_lines = [
        f"# Rapport Art Pipeline — {now_str}",
        "",
        f"- **Modèle Image :** `{img_model}` (quality=`{IMAGE_QUALITY}`)",
        f"- **Modèle Vision QA :** `{vision_model}`",
        f"- **Générés sur ce run :** {len(generated_ids)} ({', '.join(generated_ids) or 'aucun'})",
        f"- **Nouvellement verrouillés (>= {LOCK_SCORE}) :** {', '.join(newly_locked) or 'aucun'}",
        f"- **Progression globale :** **{locked_count}/{total_count} LOCK** | {missing_count} manquant(s)",
        f"- **Synthèse DA :** {audit_data.get('global_note', 'N/A') if isinstance(audit_data, dict) else 'N/A'}",
        "",
    ]
    if gen_errors:
        report_lines.append("## Erreurs génération\n" + "\n".join(f"- {e}" for e in gen_errors) + "\n")
    if vision_err:
        report_lines.append(f"## Erreur Vision QA\n- {vision_err}\n")
    report_lines.append("## Détail par asset\n" + "\n".join(rows) + "\n")

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    if gen_errors or vision_err:
        print("::warning::Génération ou audit partiel, voir docs/art_qa_report.md")
    print(f"Art pipeline terminé : {locked_count}/{total_count} LOCK, {missing_count} manquant(s).")


if __name__ == "__main__":
    main()
