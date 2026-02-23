import os
import shutil

# 1. Chỉ định thư mục nguồn và thư mục đích
source_folder = "D:/Du lieu may cu/du lieu cu"
destination_folder = "D:/Anh_da_phan_loai"

# Kiểm tra nếu thư mục đích chưa tồn tại thì tạo mới
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# 2. Duyệt qua tất cả các file trong thư mục nguồn
for filename in os.listdir(source_folder):
    # Lấy đường dẫn đầy đủ của file
    source_path = os.path.join(source_folder, filename)

    # 3. Kiểm tra xem file có phải là ảnh không
    # Thêm các đuôi file ảnh khác nếu cần
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
        # Lấy đường dẫn đầy đủ của file ở thư mục đích
        destination_path = os.path.join(destination_folder, filename)

        # 4. Di chuyển file
        try:
            shutil.move(source_path, destination_path)
            print(f": {filename}")
        except FileNotFoundError:
            print(f": {filename}")
        except Exception as e:
            print(f" {filename}: {e}")

print("\nok.")