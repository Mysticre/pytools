import os
import json

# 設定區
input_folder = "my_files"       # 放要打包的所有檔案的資料夾
output_text = "all_in_one.txt"  # 打包後的超長文字檔

def pack_files(folder, out_txt):
    package = {}
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        if os.path.isfile(file_path):
            with open(file_path, "rb") as f:
                # 讀取二進位並轉成 Hex 字串，存入字典
                package[filename] = f.read().hex()
    
    # 將所有資料轉成 JSON 格式存進 TXT
    with open(out_txt, "w", encoding="utf-8") as f:
        json.dump(package, f)
    print(f"打包完成！已將 {len(package)} 個檔案存入 {out_txt}")

# 執行打包
pack_files(input_folder, output_text)