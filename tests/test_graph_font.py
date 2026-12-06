import unittest

import STGCHAR as font


class Raster:
    def __init__(self):
        self.rgb=None
        self.pixels=set()
        self.calls=0

    def pen(self,*args):
        pass

    def color(self,*rgb):
        self.rgb=rgb

    def line(self,x0,y0,x1,y1):
        self.calls+=1
        if self.rgb==(255,255,255):
            return
        x0,y0,x1,y1=map(round,(x0,209-y0,x1,209-y1))
        dx,dy=abs(x1-x0),-abs(y1-y0)
        sx,sy=1 if x0<x1 else -1,1 if y0<y1 else -1
        error=dx+dy
        while True:
            self.pixels.add((x0,y0))
            if (x0,y0)==(x1,y1):
                return
            twice=2*error
            if twice>=dy:
                error+=dy
                x0+=sx
            if twice<=dx:
                error+=dx
                y0+=sy


class GraphFont(unittest.TestCase):
    def test_every_glyph_keeps_its_bitmap_pixels(self):
        for index,char in enumerate(font._CHARS):
            with self.subTest(char=char):
                plot=Raster()
                font.ink(plot,char,20,40,(0,0,0))
                expected={(20+col,40+row)
                          for col,bits in enumerate(font._GLYPHS[5*index:5*index+5])
                          for row in range(7) if bits&(1<<row)}
                self.assertEqual(plot.pixels,expected)

    def test_hypothesis_labels_do_not_redraw_neighbor_connections(self):
        plot=Raster()
        for label in ('CV=1.645','TS=0.6732','alpha=0.05','p-hat','z=0',
                      'H0=0.1','z=1.645','0.1302','z=0.6732','0.11236'):
            font.ink(plot,label,20,40,(0,0,0))
        # The former renderer made 1,962 calls for these labels.
        self.assertLessEqual(plot.calls,700)


if __name__=='__main__':
    unittest.main()
