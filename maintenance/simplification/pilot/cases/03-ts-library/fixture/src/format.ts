export function formatName(given: string, family: string): string {
  return [given.trim(), family.trim()].filter(Boolean).join(" ");
}
