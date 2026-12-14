export function youtubeEmbedUrl(youtubeId) {
  if (typeof youtubeId !== "string" || !/^[A-Za-z0-9_-]{11}$/.test(youtubeId)) {
    throw new TypeError("Geçersiz YouTube video kimliği.");
  }
  return `https://www.youtube.com/embed/${youtubeId}`;
}
