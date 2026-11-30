// Permalink tinh tu slug — phong truong hop Sveltia ghi permalink rong/sai
// (/de//) hoac khong ghi permalink. Ghi de permalink trong front matter
// (eleventyComputed co do uu tien cao hon) nhung cho ra dung URL nhu cu,
// vi moi bai deu co slug, va permalink cu cung la /de/{{ slug }}/.
//
// (Dot 2, muc 4/7) An bai nhap va bai hen gio khoi build: draft: true hoac
// chua toi gio dang (publishAt gio Viet Nam, hoac date trong tuong lai neu
// khong co publishAt) -> permalink: false (khong ghi file HTML) +
// eleventyExcludeFromCollections (khong vao collections.all -> khong vao
// sitemap/search.json). Bai tu len o lan rebuild dinh ky sau gio hen.
const { isLive } = require("../../../scripts/publish-time");

module.exports = {
  eleventyComputed: {
    permalink: (data) => (isLive(data) ? `/de/${data.slug || data.page.fileSlug}/` : false),
    eleventyExcludeFromCollections: (data) => !isLive(data),
  },
};
