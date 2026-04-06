import argparse
import os
import glob
import sys
from PIL import Image

def process_image(input_path, output_dir):
    target_w, target_h = 2816, 1584 
    base_name = os.path.basename(input_path)
    file_root, _ = os.path.splitext(base_name)
    output_path = os.path.join(output_dir, f"{file_root}_104.png")

    try:
        img = Image.open(input_path).convert("RGB")
        canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
        img.thumbnail((target_w, target_h), Image.Resampling.LANCZOS)
        
        offset = ((target_w - img.width) // 2, (target_h - img.height) // 2)
        canvas.paste(img, offset)
        
        canvas.save(output_path, "PNG")
        print(f"[+] 成功: {output_path}")
    except Exception as e:
        print(f"[!] 錯誤: 無法處理 {input_path} -> {e}")

def main():
    # 自定義 Help 說明
    usage_example = """
使用範例:
  輸入參數為 任意圖檔檔案名稱 輸出資料夾
  ex: python fix_104.py *.jpg output_folder
  ex: python fix_104.py my_photo.png my_results
    """
    
    parser = argparse.ArgumentParser(
        description="104 履歷圖片比例修復工具, 轉換為png檔案",
        epilog=usage_example,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    # 設定依序填入的兩個參數
    parser.add_argument("input", help="輸入檔案名稱 (支援 *.jpg 處理)")
    parser.add_argument("outdir", help="輸出資料夾名稱 (處理後的 PNG 會放在這)")

    # 如果沒給參數，直接顯示 help
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    # 自動建立輸出目錄
    if not os.path.exists(args.outdir):
        os.makedirs(args.outdir)
        print(f"[*] 建立輸出資料夾: {args.outdir}")

    # 批次邏輯
    files = glob.glob(args.input)
    if not files:
        print(f"[-] 找不到符合條件的檔案: {args.input}")
        return

    print(f"[*] 開始處理共 {len(files)} 個檔案...")
    for f in files:
        process_image(f, args.outdir)
    print("[*] 任務結束。")

if __name__ == "__main__":
    main()

