"""Numbers that the shots and the finishing step both need. Change them here only."""
FPS=25                                                         # frames a second
W,H=1280,720                                                   # finished size; keep it the same shape as the render size in base.reset()
ORDER=['arrive','lookup','nudge','lean','topple']              # order of the shots in the film
LEN=dict(arrive=95,lookup=70,nudge=66,lean=64,topple=240)      # frames in each shot
HIT=1.24                                                       # second of 'topple' when the number hits the floor (dust, thud, pictures and shake follow it)
STILL=58                                                       # last full frame of 'topple'; after it only the patch around the animal is drawn again
BOX=(.14,.335,.04,.50)                                         # that patch: left, right, bottom, top, as shares of the frame. It must hold the animal
LINE_TEXT='Well, that landed.'
NAME=('Pombrel','7')                                           # the name, then the number that tips over
