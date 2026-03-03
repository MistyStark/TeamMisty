from PIL import Image, ImageChops
import os

input_path = r"D:\100_MyFolderD\000_TeamMisty\040_Remotion\0010_Introduction\public\tv_frame.png"
output_path = r"D:\100_MyFolderD\000_TeamMisty\040_Remotion\0010_Introduction\public\tv_frame_transparent.png"

def process_tv_frame(input_p, output_p):
    # 1. 画像を開いてRGBAに変換
    img = Image.open(input_p).convert("RGBA")
    
    # 2. 白背景を透明化してクロップ（余白除去）のための準備
    # 背景がほぼ白 (R,G,B > 240) の部分を一旦判定
    datas = img.getdata()
    temp_data = []
    for item in datas:
        r, g, b, a = item
        if r > 240 and g > 240 and b > 240:
            temp_data.append((255, 255, 255, 0)) # 透明
        else:
            temp_data.append(item)
    img.putdata(temp_data)
    
    # 3. 透過部分を除いたバウンディングボックスを取得してクロップ
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
        print(f"Cropped to bounding box: {bbox}")

    # 4. 画面中央の緑色部分を改めて透過
    datas = img.getdata()
    final_data = []
    for item in datas:
        r, g, b, a = item
        # グリーンバック部分の検出ロジック (Gが卓越している)
        if g > 100 and g > r * 1.1 and g > b * 1.1:
            final_data.append((0, 0, 0, 0))
        else:
            final_data.append(item)
    
    img.putdata(final_data)
    img.save(output_p, "PNG")
    print(f"Final processed image saved to: {output_p}")

if __name__ == "__main__":
    process_tv_frame(input_path, output_path)
