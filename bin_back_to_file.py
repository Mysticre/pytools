import os
import json

# 設定區
input_text = "all_in_one.txt"   # 收到的打包文字檔
output_folder = "restored_data" # 還原後檔案放哪裡

def unpack_files(in_txt, out_folder):
    if not os.path.exists(out_folder):
        os.makedirs(out_folder)
        
    with open(in_txt, "r", encoding="utf-8") as f:
        package = json.load(f)
    
    for filename, hex_data in package.items():
        file_path = os.path.join(out_folder, filename)
        with open(file_path, "wb") as f:
            f.write(bytes.fromhex(hex_data))
        print(f"已還原: {filename}")

# 執行還原
unpack_files(input_text, output_folder)