export function sid() {
  const key = "tokenminning.sid";
  const found = localStorage.getItem(key);
  if (found) return found;
  const next = crypto.randomUUID().replaceAll("-", "");
  localStorage.setItem(key, next);
  return next;
}

export function name() {
  const key = "tokenminning.name";
  const found = localStorage.getItem(key);
  if (found) return found;
  const next = `Player ${Math.floor(Math.random() * 900 + 100)}`;
  localStorage.setItem(key, next);
  return next;
}

export function setName(value: string) {
  localStorage.setItem("tokenminning.name", value);
}
