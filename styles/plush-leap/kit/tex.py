import sys,json; sys.path.insert(0,'.'); import shot
J=[]
for s in sys.argv[1:]: J+=json.load(open(f'work/tx/{s}.json'))
shot.run(J); print(len(J))
