"""Contestant one alone: the empty room plus his side of the line-up. python3 standa.py"""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
m=Image.new('L',(1080,1920),0);ImageDraw.Draw(m).polygon([(0,0),(490,0),(490,1090),(577,1118),(577,1920),(0,1920)],fill=255);m=m.filter(ImageFilter.GaussianBlur(7))
Image.composite(Image.open('r/standAB.png').convert('RGB'),Image.open('r/empty.png').convert('RGB'),m).save('r/standA.png')
import os;os.makedirs('r/standA-m',exist_ok=True)
a=np.array(Image.open('r/standAB-m/00.png'));a[...,3]=(a[...,3]*(np.asarray(m)/255.)).astype(np.uint8);Image.fromarray(a).save('r/standA-m/00.png')
b=np.array(Image.open('r/standAB-m/00.png'));b[...,3]=(b[...,3]*(np.asarray(m)<3)).astype(np.uint8);os.makedirs('r/standB-m',exist_ok=True);Image.fromarray(b).save('r/standB-m/00.png')
