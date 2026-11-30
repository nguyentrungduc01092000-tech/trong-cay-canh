// optimize-media.js — Toi uu anh goc (src/media) khi build (Dot 2, muc 8):
// resize canh dai nhat ve toi da 1600px + doi sang WebP; file nao da WebP
// va <=1600px thi copy nguyen (khong ma hoa lai, khong mat chat luong).
// Ghi ra _site/media, thay cho passthrough nguyen ban (da bo o
// eleventy.config.js). Anh trong bai/cover hien thi qua shortcode
// {% image %} (da sinh ban 400/800/1200w WebP/AVIF/JPEG) va OG (1200x630
// JPEG) — buoc nay chi toi uu file goc duoc phat hanh o /media/ (hien 23M,
// khong co trang nao link truc tiep nhung van nam trong artifact deploy).
// Chay trong `npm run build`, sau eleventy. Co che bo qua theo mtime de
// build tang dan nhanh: file dich moi hon file nguon thi khong lam lai.
const fs = require("fs");
const path = require("path");
const sharp = require("sharp");

const SRC = path.join(__dirname, "..", "src", "media");
const DST = path.join(__dirname, "..", "_site", "media");
const MAX_SIDE = 1600;
const WEBP_QUALITY = 82;

function walk(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(p));
    else if (e.isFile()) out.push(p);
  }
  return out;
}

(async () => {
  if (!fs.existsSync(SRC)) {
    console.log("optimize-media: khong co src/media — bo qua");
    return;
  }
  let nCopy = 0;
  let nOpt = 0;
  let nSkip = 0;
  let bytesIn = 0;
  let bytesOut = 0;
  for (const src of walk(SRC).sort()) {
    const rel = path.relative(SRC, src);
    const ext = path.extname(src).toLowerCase();
    const inSize = fs.statSync(src).size;
    bytesIn += inSize;
    // Chi xu ly anh raster; file khac (vd .svg) copy nguyen.
    if (![".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif"].includes(ext)) {
      const dst = path.join(DST, rel);
      fs.mkdirSync(path.dirname(dst), { recursive: true });
      if (fs.existsSync(dst) && fs.statSync(dst).mtimeMs >= fs.statSync(src).mtimeMs) {
        nSkip++;
        bytesOut += fs.statSync(dst).size;
        continue;
      }
      fs.copyFileSync(src, dst);
      nCopy++;
      bytesOut += inSize;
      continue;
    }
    let meta;
    try {
      meta = await sharp(src).metadata();
    } catch (e) {
      console.log(`optimize-media: CANH BAO khong doc duoc ${rel} (${e.message}) — copy nguyen`);
      const dst = path.join(DST, rel);
      fs.mkdirSync(path.dirname(dst), { recursive: true });
      fs.copyFileSync(src, dst);
      nCopy++;
      bytesOut += inSize;
      continue;
    }
    const needResize = Math.max(meta.width || 0, meta.height || 0) > MAX_SIDE;
    const needConvert = (meta.format || "").toLowerCase() !== "webp";
    // Doi duoi .jpg/.png/... -> .webp khi doi dinh dang.
    const dstRel = needConvert ? rel.replace(/\.[^.]+$/, ".webp") : rel;
    const dst = path.join(DST, dstRel);
    // Neu file dich da moi hon nguon thi bo qua (build tang dan).
    if (fs.existsSync(dst) && fs.statSync(dst).mtimeMs >= fs.statSync(src).mtimeMs) {
      nSkip++;
      bytesOut += fs.statSync(dst).size;
      continue;
    }
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    if (!needResize && !needConvert) {
      fs.copyFileSync(src, dst);
      nCopy++;
      bytesOut += inSize;
      continue;
    }
    let pipe = sharp(src);
    if (needResize) pipe = pipe.resize(MAX_SIDE, MAX_SIDE, { fit: "inside", withoutEnlargement: true });
    const buf = await pipe.webp({ quality: WEBP_QUALITY }).toBuffer();
    fs.writeFileSync(dst, buf);
    nOpt++;
    bytesOut += buf.length;
    console.log(
      `optimize-media: ${rel} ${meta.width}x${meta.height} ${meta.format} ` +
        `-> ${dstRel} (${(inSize / 1024).toFixed(0)} KB -> ${(buf.length / 1024).toFixed(0)} KB)`
    );
  }
  // Xoa file dich mo coi (nguon da xoa): chi xoa file anh trong _site/media
  // khong con nguon tuong ung (giua nguyen ten hoac ten sau khi doi .webp).
  const srcRels = new Set(
    walk(SRC).map((p) => {
      const rel = path.relative(SRC, p);
      const ext = path.extname(rel).toLowerCase();
      return [".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif"].includes(ext)
        ? rel.replace(/\.[^.]+$/, ".webp")
        : rel;
    })
  );
  if (fs.existsSync(DST)) {
    for (const f of walk(DST)) {
      if (!srcRels.has(path.relative(DST, f))) {
        fs.unlinkSync(f);
        console.log(`optimize-media: xoa file mo coi ${path.relative(DST, f)}`);
      }
    }
  }
  console.log(
    `optimize-media: xong — copy nguyen ${nCopy}, toi uu ${nOpt}, bo qua (da moi) ${nSkip}; ` +
      `${(bytesIn / 1024 / 1024).toFixed(1)} MB -> ${(bytesOut / 1024 / 1024).toFixed(1)} MB`
  );
})().catch((e) => {
  console.error("optimize-media: LOI", e);
  process.exit(1);
});
