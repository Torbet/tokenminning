export function estimate(text: string) {
  const words = text.trim().match(/\S+/g)?.length ?? 0;
  return Math.max(0, Math.ceil(words * 1.35));
}
