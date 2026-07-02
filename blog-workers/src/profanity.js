const PROFANITY_MESSAGE =
  "Your content contains inappropriate language. Please revise and try again.";

const PROFANE_WORDS = new Set([
  "fuck", "fucking", "fucker", "fucked", "fucks", "fack", "motherfucker",
  "shit", "shitting", "shitty", "bullshit",
  "bitch", "bitches", "bitchy",
  "bastard", "bastards",
  "damn", "dammit",
  "dick", "dicks",
  "piss", "pissed", "pissing",
  "slut", "sluts",
  "whore", "whores",
  "cunt", "cunts",
  "cock", "cocks",
  "nigger", "nigga",
  "faggot", "fag",
  "retard", "retarded",
  "asshole", "assholes",
]);

const LEET = { "@": "a", "0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "$": "s", "!": "i" };

function normalize(text) {
  let s = String(text || "").toLowerCase();
  for (const [from, to] of Object.entries(LEET)) {
    s = s.split(from).join(to);
  }
  return s;
}

export function containsProfanity(text) {
  if (!text || !String(text).trim()) return false;
  const normalized = normalize(text);
  const tokens = normalized.match(/[a-z]+/g) || [];
  if (tokens.some((token) => PROFANE_WORDS.has(token))) return true;
  const compact = normalized.replace(/[^a-z]/g, "");
  for (const word of PROFANE_WORDS) {
    if (word.length >= 4 && compact.includes(word)) return true;
  }
  return false;
}

export { PROFANITY_MESSAGE };
