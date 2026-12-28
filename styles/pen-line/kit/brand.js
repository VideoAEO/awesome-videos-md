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
  // The way the pen travels: one list of points that goes over every line without lifting. The first point is where
  // the pen arrives, coming in from the right. Going over a line twice is fine. Leave it empty and the pen draws
  // `lines` one after the other instead, or the outlines of `shapes`.
  pen: [[51, 50], [13, 50], [32, 14], [51, 50], [41, 50], [32, 32], [23, 50], [26.5, 43], [37.5, 43]],
  // A mark made of filled shapes instead: leave `lines` empty and paste each path's d="..." here,
  // scaled to the 64 box. The pen then runs round the outline and the shape fills in after it.
  shapes: [],
};
