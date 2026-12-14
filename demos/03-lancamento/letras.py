import cairo, numpy as np, math
def start(w,h):
 global im,ctx
 im=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)
 ctx=cairo.Context(im)
 ctx.translate(w*.5,h*.5);ctx.scale(h/1080,h/1080)
def read():
 im.flush()
 return np.frombuffer(im.get_data(),np.uint8).reshape(im.get_height(),im.get_width(),4).copy()
def typeface(serif=False):
 ctx.select_font_face('serif' if serif else 'sans-serif',cairo.FONT_SLANT_ITALIC if serif else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL if serif else cairo.FONT_WEIGHT_BOLD)
 fo=cairo.FontOptions();fo.set_hint_metrics(cairo.HINT_METRICS_OFF);fo.set_hint_style(cairo.HINT_STYLE_NONE);ctx.set_font_options(fo)
cursors=[]
def opening():
 start(3840,2160)
 k=0
 for line,f,y,slant,track in [('Faça o mar',198,-33,False,-10),('virar estrelas',186,177,True,-7)]:
  typeface(slant);ctx.set_font_size(f)
  adv=[ctx.text_extents(l)[4]+track for l in line]
  x=-.5*(sum(adv)-track+(54 if slant else 0))
  for l,d in zip(line,adv):
   cursors.append(((x+(25 if slant else 17))/1080,(-y+70)/1080))
   k+=1
   ctx.set_source_rgba(0,k/32,1 if slant else 0,1)
   ctx.move_to(x,y); ctx.show_text(l)
   x+=d
  if slant:
   dot=x+28
   cursors.extend([((dot-2)/1080,(-y+70)/1080),((dot+46)/1080,(-y+70)/1080)])
 return read()
def end():
 start(3840,2160)
 # Desenho próprio do título. Altura de caixa alta 180.
 ctx.set_source_rgb(0,0,1)
 ctx.set_line_width(26);ctx.set_line_cap(cairo.LINE_CAP_BUTT);ctx.set_line_join(cairo.LINE_JOIN_ROUND)
 def line(*p):
  ctx.move_to(*p[0])
  for xy in p[1:]:
   if len(xy)==2:ctx.line_to(*xy)
   else:ctx.curve_to(*xy)
  ctx.stroke()
 def A():
  ctx.move_to(0,180);ctx.line_to(80,0);ctx.line_to(106,0);ctx.line_to(186,180);ctx.line_to(155,180);ctx.line_to(93,36);ctx.line_to(31,180);ctx.fill()
  line((47,129),(139,129))
 ctx.save();ctx.translate(-730,-149)
 A()
 ctx.translate(214,0)
 line((133,44),(116,2,13,0,15,51),(17,103,136,71,136,128),(136,176,32,185,10,133))
 ctx.translate(184,0)
 line((0,13),(159,13));line((79.5,14),(79.5,180))
 ctx.translate(202,0)
 line((13,180),(13,13),(85,13),(156,13,156,105,85,105),(13,105))
 line((84,103),(139,172))
 ctx.translate(177,0);A()
 ctx.translate(286,0)
 line((102,6),(79,31,46,65,28,92))
 ctx.save();ctx.translate(76,119);ctx.scale(1,.86);ctx.arc(0,0,57,0,math.tau);ctx.stroke();ctx.restore()
 ctx.arc(202,164,17,0,math.tau);ctx.fill()
 ctx.translate(253,0)
 line((1,13),(129,13),(56,80),(153,65,166,166,74,167),(39,167,18,157,6,135))
 ctx.restore()
 ctx.set_source_rgb(0,1,0)
 typeface(True);ctx.set_font_size(76)
 s='feito com um pedido';w=ctx.text_extents(s)[4]
 ctx.move_to(-w/2,188);ctx.show_text(s)
 return read()
if __name__=='__main__':
 opening();end()
