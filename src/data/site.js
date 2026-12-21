// Everything the website says about the school is set here, in one place.
// A value that is still null shows on the pages as "To be confirmed" and is listed by `missing` below.

export const site = {
  name: 'Hamirani Academy',
  slogan: 'Masti ki Pathshala, à la française',
  tagline: 'Live French classes in small batches, from A1 to C1.',
  live: true,             // false: test address, search engines are asked to stay away. true: the public site.
  privacyReviewed: false, // true once a lawyer has read the privacy page; until then it carries a "Draft" note
  founder: 'Nasir Hamirani',
  founderBio: null,       // two or three sentences about the teacher, in his own words
  email: null,            // the school's contact address
  whatsapp: null,         // number with country code, digits only, e.g. 919812345678
  registerUrl: null,      // link to the registration form
  batchSize: null,        // e.g. 'up to 8 students'
  classLength: null,      // e.g. '60 minutes, three times a week'
  teachingLanguage: null, // e.g. 'French, with help in English and Hindi when needed'
};

// The five levels follow the Common European Framework of Reference for Languages (CEFR).
// fee and duration: null until the school sets them.
export const levels = [
  { id: 'a1', say: 'Bonjour !', means: "Hello!", name: 'A1', title: 'Beginner', can: 'Introduce yourself, ask and answer simple questions, and get by in everyday situations when people speak slowly.', fee: null, duration: null },
  { id: 'a2', say: 'Ça va ?', means: "How are you?", name: 'A2', title: 'Elementary', can: 'Talk about your family, work, shopping and where you live, and handle short, routine conversations.', fee: null, duration: null },
  { id: 'b1', say: 'Allons-y !', means: "Let's go!", name: 'B1', title: 'Intermediate', can: 'Manage most situations while travelling, describe experiences and plans, and give reasons for your opinions.', fee: null, duration: null },
  { id: 'b2', say: 'Bien sûr.', means: "Of course.", name: 'B2', title: 'Upper intermediate', can: 'Speak with native speakers with ease, follow complex texts, and argue a point of view clearly.', fee: null, duration: null },
  { id: 'c1', say: 'Formidable !', means: "Wonderful!", name: 'C1', title: 'Advanced', can: 'Express yourself fluently and precisely for study, work and social life, and understand long, demanding texts.', fee: null, duration: null },
];

// A few French words for the home page: the word, how to say it roughly, what it means.
export const words = [
  { fr: 'bonjour', means: 'hello' },
  { fr: 'merci', means: 'thank you' },
  { fr: 's’il vous plaît', means: 'please' },
  { fr: 'à bientôt', means: 'see you soon' },
];

// The next batches. Empty until the schedule is connected. Example of one line:
// { level: 'A1', starts: '2027-01-18', days: 'Mon, Wed, Fri', time: '19:00 IST', seats: 'open' }
export const batches = [];

// Is there a way for a student to reach the school? Until there is, the Register page says "Registration opens soon".
export const reachable = Boolean(site.registerUrl || site.email || site.whatsapp);

export const missing = [
  ...Object.entries(site).filter(([k, v]) => v === null).map(([k]) => k),
  ...levels.filter(l => l.fee === null).map(l => `fee ${l.name}`),
  ...levels.filter(l => l.duration === null).map(l => `duration ${l.name}`),
  ...(batches.length ? [] : ['batches']),
];
