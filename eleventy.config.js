// Eleventy config — demo web truyen hu cau DE/PL (GitHub Pages, tinh).
const Image = require("@11ty/eleventy-img").default; // eleventy-img v7 la ESM: can .default khi require tu CommonJS
const path = require("path");
// Logic gio dang dung chung (Dot 2, muc 4/7): publishAt gio Viet Nam, hoac
// date neu khong co publishAt; draft: true thi khong dang.
const { isLive: pubIsLive, isScheduled: pubIsScheduled } = require("./scripts/publish-time");

function isPublished(post) {
  return post && post.data ? pubIsLive(post.data) : false;
}
function isScheduled(post) {
  return post && post.data ? pubIsScheduled(post.data) : false;
}

module.exports = function (eleventyConfig) {
  // --- Loc ngon ngu luc build (Phuong an A, Ruler 15:52 27/11) ---
  // SITE_LANG=de -> chi dung tieng Duc (sunbow.click); SITE_LANG=pl -> chi
  // dung tieng Ba Lan (plasma.click); khong dat -> dung ca 2 ngon ngu (ban
  // gop cu, chi dung khi phat trien local). File .md ngon ngu kia GIU NGUYEN
  // trong repo (khong xoa) — chi loai khoi ban build.
  const SITE_LANG = process.env.SITE_LANG || "";
  if (SITE_LANG && SITE_LANG !== "de" && SITE_LANG !== "pl") {
    throw new Error(`SITE_LANG khong hop le: ${JSON.stringify(SITE_LANG)} (chi duoc "de" hoac "pl")`);
  }
  const OTHER_LANG = SITE_LANG === "de" ? "pl" : SITE_LANG === "pl" ? "de" : "";
  if (OTHER_LANG) {
    // Loai toan bo cay ngon ngu kia khoi build (bai, trang index, chuyen muc,
    // trang phap ly, search.json) — _site se khong co file nao cua ngon ngu do.
    eleventyConfig.ignores.add(`src/${OTHER_LANG}/**`);
  }
  if (SITE_LANG === "pl") {
    // Dashboard la trang tieng Duc (canonical sunbow) — chi co tren ban de.
    eleventyConfig.ignores.add("src/dashboard.njk");
  }
  // Cho template biet dang build ngon ngu nao ("de" | "pl" | "both").
  eleventyConfig.addGlobalData("build_lang", SITE_LANG || "both");

  // --- Static passthrough ---
  eleventyConfig.addPassthroughCopy({ "src/assets": "assets" });
  eleventyConfig.addPassthroughCopy({ "src/admin": "admin" });
  // Anh goc trong src/media KHONG copy nguyen ban nua (Dot 2, muc 8):
  // scripts/optimize-media.js resize canh dai nhat ve toi da 1600px + doi
  // sang WebP roi moi ghi ra _site/media (chay trong `npm run build`).
  eleventyConfig.addPassthroughCopy("src/ads.txt");

  // --- Bo loc ngay ban dia: {{ date | dateLocalized('de-DE') }} ---
  eleventyConfig.addFilter("dateLocalized", (date, locale) => {
    if (!date) return "";
    return new Intl.DateTimeFormat(locale || "de-DE", {
      day: "numeric",
      month: "long",
      year: "numeric",
    }).format(new Date(date));
  });
  eleventyConfig.addFilter("wordCount", (text) => {
    if (!text) return 0;
    return String(text).replace(/<[^>]+>/g, " ").trim().split(/\s+/).length;
  });
  // Bo loc date toi gian kieu strftime: %Y, %m, %d (dung cho datetime + nam ban quyen).
  eleventyConfig.addFilter("date", (value, format) => {
    const d = value === "now" ? new Date() : new Date(value);
    if (isNaN(d)) return "";
    const pad = (n) => String(n).padStart(2, "0");
    return (format || "%Y-%m-%d")
      .replace("%Y", d.getFullYear())
      .replace("%m", pad(d.getMonth() + 1))
      .replace("%d", pad(d.getDate()));
  });

  // Bo loc mau SEO (Dot 2, muc 6): thay {{ten}} trong mau o Settings bang
  // gia tri that; cho khong biet -> chuoi rong. Khong eval, chi thay chuoi.
  // KHONG don dau phan cach thua: mau mac dinh "{{title}} | {{site_name}}"
  // phai cho ra dung hanh vi cu, ke ca khi site_name rong (trang dashboard
  // tren live co <title> "Dashboard | ") — don sach se lam lech voi live.
  // og:title giu logic cu (seo_title hoac title tran), khong dung mau, vi
  // mau se doi og:title cua trang khong co seo_title (xem base.njk).
  eleventyConfig.addFilter("seoTemplate", (tpl, data) => {
    if (!tpl) return "";
    return String(tpl).replace(/\{\{\s*(\w+)\s*\}\}/g, (_, k) =>
      data && data[k] != null ? String(data[k]) : "");
  });

  // --- Shortcode anh responsive: nhieu co + dinh dang hien dai, giu anh goc ---
  // Dung: {% image "src/media/covers/hund.jpg", "Mo ta anh", "eager" %}
  eleventyConfig.addAsyncShortcode("image", async function (src, alt, loading) {
    // Sveltia ghi cover dang /media/... (theo public_folder); file doi viet
    // dang src/media/... — chap nhan ca 2, deu tro toi src/media/... tren dia.
    // (Khong doi public_folder trong config: doi se lam hong xem truoc anh
    // trong admin Sveltia.)
    let diskSrc = src;
    if (diskSrc.startsWith("/media/")) diskSrc = "src" + diskSrc;
    const srcPath = path.join(__dirname, diskSrc);
    const metadata = await Image(srcPath, {
      widths: [400, 800, 1200],
      formats: ["avif", "webp", "jpeg"],
      outputDir: "./_site/img/",
      urlPath: "/img/",
      filenameFormat: function (id, src, width, format) {
        const name = path.basename(src, path.extname(src));
        return `${name}-${width}w.${format}`;
      },
    });
    return Image.generateHTML(metadata, {
      alt: alt || "",
      loading: loading || "lazy",
      decoding: "async",
      sizes: "(max-width: 600px) 400px, (max-width: 1000px) 800px, 1200px",
    });
  });

  // --- Bo loc chuyen muc: URL trang chuyen muc + loc bai theo ten chuyen muc ---
  // categories.json la nguon chuan cho ten hien thi (de/pl) + key (slug).
  const categories = require("./src/_data/categories.json");
  eleventyConfig.addFilter("categoryUrl", (name, lang) => {
    if (!name) return "";
    const found = categories.find((c) => c[lang] === name);
    if (!found) return "";
    return `/${lang}/${lang === "de" ? "kategorie" : "kategoria"}/${found.key}/`;
  });
  // --- Truyen nhieu phan (Ruler 12:32 30/11): 1 truyen = N file .md (moi
  // file 1 phan, chung slug/series). Chi phan 1 dai dien cho truyen trong
  // danh sach (trang chu, chuyen muc); phan 2..N chi co o URL
  // rieng /<lang>/<slug>/part/<n>/ + sitemap. search.json LIET KE DU MOI
  // PHAN (Ruler 01/12, N-HC-2): moi phan co URL rieng. Bai khong co truong
  // part la truyen 1 phan nhu cu.
  function isFirstPart(p) {
    if (!p || !p.data) return true;
    const n = p.data.part;
    return n == null || n === "" || Number(n) === 1;
  }
  eleventyConfig.addFilter("firstParts", (posts) => {
    if (!posts) return [];
    return posts.filter(isFirstPart);
  });
  // Cac phan cua 1 series (cung data.series), sap theo so phan tang dan.
  eleventyConfig.addFilter("seriesParts", (posts, series) => {
    if (!posts || !series) return [];
    return posts
      .filter((p) => p.data && p.data.series === series)
      .sort((a, b) => (Number(a.data.part) || 0) - (Number(b.data.part) || 0));
  });
  // Phan ke cua 1 phan: delta -1 = phan truoc, +1 = phan tiep (null neu khong co).
  eleventyConfig.addFilter("partSibling", (parts, part, delta) => {
    if (!parts) return null;
    const n = Number(part) + Number(delta);
    return parts.find((p) => p.data && Number(p.data.part) === n) || null;
  });

  eleventyConfig.addFilter("postsInCategory", (posts, name) => {
    if (!posts || !name) return [];
    return posts.filter((p) => p.data && p.data.category === name && isFirstPart(p));
  });
  eleventyConfig.addFilter("categoryCount", (posts, name) => {
    if (!posts || !name) return 0;
    return posts.filter((p) => p.data && p.data.category === name && isFirstPart(p)).length;
  });

  // --- Collections: bai da dang (khong nhap, khong hen gio) ---
  function postsFor(lang) {
    return (collectionApi) => {
      const glob = `src/${lang}/posts/*.md`;
      return collectionApi
        .getFilteredByGlob(glob)
        .filter(isPublished)
        .sort((a, b) => b.date - a.date);
    };
  }
  function allFor(lang) {
    return (collectionApi) => {
      const glob = `src/${lang}/posts/*.md`;
      return collectionApi
        .getFilteredByGlob(glob)
        .filter((p) => p.data && p.data.draft !== true)
        .sort((a, b) => b.date - a.date);
    };
  }
  function scheduledFor(lang) {
    return (collectionApi) =>
      collectionApi.getFilteredByGlob(`src/${lang}/posts/*.md`).filter(isScheduled);
  }
  eleventyConfig.addCollection("posts_de", postsFor("de"));
  eleventyConfig.addCollection("posts_pl", postsFor("pl"));
  eleventyConfig.addCollection("all_de", allFor("de"));
  eleventyConfig.addCollection("all_pl", allFor("pl"));
  eleventyConfig.addCollection("scheduled_de", scheduledFor("de"));
  eleventyConfig.addCollection("scheduled_pl", scheduledFor("pl"));

  return {
    dir: { input: "src", output: "_site", includes: "_includes", data: "_data" },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk",
    templateFormats: ["md", "njk", "html"],
  };
};
