// Your brand, your words and your clip. This is the only file you have to change.
window.BRAND = {
  person: 'Andy Dao',                         // the speaker's name, as shown on screen
  name: 'VideoAEO',                           // the brand name
  tagline: 'Your video marketing, unlocked.', // '' leaves the line out
  address: 'videoaeo.com',                    // '' leaves the line out
  logo: 'logo.svg',                           // a square logo, with its tile
  color: '#0b5cff',                           // main brand colour. prep.py also colours the room with it
  link: '#0a45cc',                            // a darker shade of it, for the web address
  dark: '#0c1020',                            // words and the subtitle bar
  light: '#f2f5fd',                           // the light background

  // What your viewers already have. These float behind the speaker. Always 15.
  cards: ['Case study', 'Research report', 'How-to guide', 'Our opinion', 'Customer story', 'Buyer’s guide', 'Industry data', 'Founder’s notes', 'Product guide', 'Lessons learned', 'Benchmarks', 'Field notes', 'FAQ', 'Playbook', 'Interview'],
  empty: 'No videos yet',                     // what they are missing (intro)
  page: ['Your', 'blog post'],                // the page that turns into a video (intro)
  steps: ['Script', 'Recording', 'Editing'],  // the work you take off them (intro)
  made: 'Your next video',                    // what the cards turn into (outro)

  // subs: [from, to, words], in seconds of the finished file.
  // clip: [second in the finished file, second in your footage]. One unbroken stretch, always moving forward.
  //       Run a silent pause a little faster to make the speech meet the subtitles. Never jump to another part.
  intro: {
    subs: [[.1, 1.65, 'I’m going to do the intro now.'], [2.35, 3.4, 'You’re the expert.'], [3.5, 5.4, 'So why aren’t you on YouTube?'], [5.95, 7.35, 'I’m Andy from VideoAEO.'], [7.65, 9.75, 'We turn what you’ve already written'], [10.05, 11.9, 'into YouTube videos, done for you.']],
    clip: [[0, .6], [5.5, 6.1], [5.95, 7.05], [9.7, 10.8], [10.15, 11.85], [12.3, 14]],
  },
  outro: {
    subs: [[.08, .98, 'Thanks for watching.'], [1.25, 2.95, 'Got a blog post you’re proud of?'], [3.2, 5.45, 'We’ll turn it into your next video.'], [5.95, 7.7, 'See you in the next one.']],
    clip: [[0, 21.7], [.86, 22.56], [1.2, 23.41], [2.93, 25.14], [3.2, 25.62], [5.5, 27.92], [5.95, 28.99], [7.8, 30.84], [9.4, 31.2]],
  },
};
