// The speaker's name, words and footage. The logo, colours and brand name come from ../brand.js.
import L from '../brand.js';
export default { shapes: [], accent: '', ...L,
  person: 'Andy Dao',                                  // the speaker's name, as shown on screen
  ink: '#0c1020', link: '#0a45cc',                     // the name, and the brand name under it, on the white card
  logoSpot: { x: 1330, y: 300, land: 6.2, out: 9.55 }, // where the logo sits, the second it is finished, the second it leaves
  // subs: [from, to, words], in seconds of the finished file.
  subs: [[.1, 1.65, 'I’m going to do the intro now.'], [2.35, 3.4, 'You’re the expert.'], [3.5, 5.4, 'So why aren’t you on YouTube?'], [5.95, 7.35, 'I’m Andy from VideoAEO.'], [7.65, 9.75, 'We turn what you’ve already written'], [10.05, 11.9, 'into YouTube videos, done for you.']],
  // clip: [second in the finished file, second in your footage]. One unbroken stretch, always moving forward.
  //       Run a silent pause a little faster to make the speech meet the subtitles. Never jump to another part.
  clip: [[0, .6], [5.5, 6.1], [5.95, 7.05], [9.7, 10.8], [10.15, 11.85], [12.3, 14]],
};
