from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    raw_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
        {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
        {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
    ]
    
    success_count = 0
    total_files = len(raw_files)
    
    for file_data in raw_files:
        filename = file_data["filename"]
        size_bytes = file_data["size_bytes"]
        upload_at = file_data["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        is_valid, error_msg = parse_and_inspect_date(upload_at)
        
        if not is_valid:
            print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: {error_msg})\n")
            continue
            
        blocks = calculate_disk_blocks(size_bytes)
        folder_name = "audio" if filename.endswith(".mp3") else "video"
        
        safe_create_dir(folder_name)
        
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{folder_name}')\n")
        
        success_count += 1

    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()