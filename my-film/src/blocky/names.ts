/** every name a story may use. The builders in people.ts, sets.ts, looks.ts, fx.ts and crowd.ts have one entry for each; TypeScript checks that. */
export const HAIRS = ["bald", "buzz", "crop", "swoop", "spikes", "messy", "curls", "bob", "long", "ponytail", "braids", "buns", "flat", "side", "grey", "mohawk"] as const;
export const HATS = ["cap", "beanie", "band", "crown", "helmet", "chef"] as const;
export const WEARS = ["hoodie", "stripe", "stripes", "stripe sleeves", "jacket", "suit", "emblem", "number", "apron", "coat", "vest", "scarf", "backpack", "cape", "badge", "belt", "skirt", "shorts", "short sleeves", "cuffs", "watch", "beard", "glasses", "headset", "earrings"] as const;
export const SETS = ["classroom", "street", "arena"] as const;
export const LOOKS = ["class", "day", "gold", "rain", "night", "arena"] as const;
export const FXS = ["rain", "snow", "embers", "confetti", "dust", "sparks"] as const;
export const GESTURES = ["nod", "shake", "shrug", "wave", "clap", "laugh", "tremble", "bow"] as const;
export const MOODS = ["calm", "happy", "cheer", "worried", "panic", "stunned", "angry"] as const;
