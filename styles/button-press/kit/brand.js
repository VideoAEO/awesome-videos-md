// Your brand. This is the only file you have to change.
// The mark is drawn in a 64 x 64 box, the same numbers as in logo.svg.
export default {
  name: 'VideoAEO',
  tagline: 'Your video marketing, unlocked.', // '' leaves the line out
  address: 'videoaeo.com',                    // '' leaves the line out
  tile: '#0b5cff',        // colour of the logo's tile
  corner: 16,             // corner radius of the tile, in the 64 box. 32 makes a circle
  mark: '#ffffff',        // colour of the mark on the tile
  ink: '#2f2a28',         // words on a light background
  link: '#0a45cc',        // web address on a light background
  // A mark made of lines: one list of points per line, in the order you would draw them.
  lines: [
    [[32, 50], [13, 50], [32, 14], [51, 50], [32, 50]],
    [[23, 50], [32, 32], [41, 50]],
    [[26.5, 43], [37.5, 43]],
  ],
  width: 4.5,             // thickness of those lines
  // A mark made of filled shapes instead: leave `lines` empty and paste each path's d="..." here,
  // scaled to the 64 box. The light then runs round the outline and the shape fills in after it.
  shapes: [],
  button: 'Unlock',       // the word on the button in the outro. '' leaves only the play icon
  // If your mark has a triangle in it, give its three corners and the play icon turns into it.
  // If not, set this to null: the play icon shrinks away and your mark draws itself.
  triangle: [[13, 50], [32, 14], [51, 50]],
};
