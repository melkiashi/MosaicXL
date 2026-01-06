import openpyxl 
from openpyxl.styles import PatternFill
from PIL import Image

wb = openpyxl.load_workbook(r"D:\learning-path\MosaicXL\mosaic_output.xlsx")
ws = wb.active
img = Image.open(r"D:\learning-path\MosaicXL\mosaic_input.jpg")
width ,height = img.size


#make 10*10 crop and keep them
def box():   
    w_crop , h_crop = (10, 10)
    crops = []
    w_row = 0
    h_row = 0
    for h in range(0 , height , h_crop):
        for w in range(0, width , w_crop):
            box = (w, h, w + w_crop, h + h_crop)
            box_crop = img.crop((box))
            crops.append(box_crop)
            w_row +=1
        h_row +=1
    row_used_h = h_row
    row_used_w = w_row//h_row      
    return crops, row_used_h , row_used_w


#avrg of rgb each crop
def avrg_rgb(pixel):
    total = [0,0,0]
    num = len(pixel) 
    for r, g, b in pixel:
        total[0]+= r
        total[1]+= g
        total[2]+= b
         
    return tuple([t//num for t in total])

def avrg_of_each_crop():
    
    avrg_color = []
    for crop in crops:
         pixel = list(crop.getdata())
         avg = avrg_rgb(pixel)
         avrg_color.append(avg)
    return avrg_color
    
def execl_make_cell(row_used_h,row_used_w, avrg_colors):
    def rgb_to_hex(rgb):
        return '{:02X}{:02X}{:02X}'.format(*rgb)
    for h in range(row_used_h):
        for w in range(row_used_w):
            color_rgb = avrg_colors[h*row_used_w + w]  
            hex_color = rgb_to_hex(color_rgb)
            fill = PatternFill(start_color=hex_color, end_color=hex_color, fill_type="solid")
            ws.cell(row=h+1, column=w+1).fill = fill


        
crops, row_used_h, row_used_w = box()
avrg_colors = avrg_of_each_crop()
execl_make_cell(row_used_h, row_used_w, avrg_colors)


wb.save(r"D:\learning-path\MosaicXL\mosaic_output.xlsx")
       
       





























        
        