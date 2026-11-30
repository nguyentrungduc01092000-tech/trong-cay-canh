// Permalink tinh tu slug — phong truong hop Sveltia ghi permalink rong/sai
// (/pl//) hoac khong ghi permalink. Ghi de permalink trong front matter
// (eleventyComputed co do uu tien cao hon) nhung cho ra dung URL nhu cu,
// vi moi bai deu co slug, va permalink cu cung la /pl/{{ slug }}/.
//
// (Dot 2, muc 4/7) An bai nhap va bai hen gio khoi build: draft: true hoac
// chua toi gio dang (publishAt gio Viet Nam, hoac date trong tuong lai neu
// khong co publishAt) -> permalink: false (khong ghi file HTML) +
// eleventyExcludeFromCollections (khong vao collections.all -> khong vao
// sitemap/search.json). Bai tu len o lan rebuild dinh ky sau gio hen.
//
// (Truyen nhieu phan, Ruler 12:32 30/11) 1 truyen = N file .md (moi file 1
// phan, chung slug/series). Phan 1 giu URL cu /pl/<slug>/; phan 2..N o
// /pl/<slug>/part/<n>/. partLabel = "Część X/N" hien cung tieu de (H1,
// <title>, og:title). Bai thuong (khong co truong part) giu nguyen nhu cu.
const { isLive } = require("../../../scripts/publish-time");

function partNumber(data) {
  const n = Number(data.part);
  return Number.isFinite(n) ? n : null;
}

module.exports = {
  eleventyComputed: {
    permalink: (data) => {
      if (!isLive(data)) return false;
      const slug = data.slug || data.page.fileSlug;
      const n = partNumber(data);
      if (n !== null && n > 1) return `/pl/${slug}/part/${n}/`;
      return `/pl/${slug}/`;
    },
    eleventyExcludeFromCollections: (data) => !isLive(data),
    partLabel: (data) => {
      const n = partNumber(data);
      const total = Number(data.parts_total);
      if (n === null || !Number.isFinite(total)) return null;
      return `Część ${n}/${total}`;
    },
  },
};
