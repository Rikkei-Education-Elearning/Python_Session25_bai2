# Vòng lặp thể hiện tính đa hình của class bằng cách gọi phương thức use_ultimate() trên từng đối tượng trong team_heroes. 
# Với đoạn code cũ, game sẽ báo lỗi not implemented khi gọi use_ultimate() trên đối tượng Assassin vào lúc khởi tạo vì nó không có phương thức này.
# nếu đã import thư viện abc và sử dụng @abstracmethod, đối tượng assassin sẽ báo lỗi vào lúc khởi tạo vì không có phương thức use_ultimate() được ghi đè, giúp phát hiện lỗi sớm hơn thay vì để đến runtime mới phát hiện.
# Nguyên lý fail/fast được thể hiện rõ ràng ở đây: nếu có lỗi thiết kế, nó sẽ được phát hiện ngay khi khởi tạo đối tượng Assassin, thay vì để đến khi gọi use_ultimate() mới phát hiện ra lỗi. Điều này giúp lập trình viên sửa lỗi sớm hơn và tránh
from abc import ABC, abstractmethod
# Lớp cha: Khuôn mẫu Tướng (Dùng thư viện ABC)
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        # Ném ra lỗi nếu lớp con quên ghi đè hàm này
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")

# Lớp con 1: Pháp Sư (Code đúng)
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Lỗi thiết kế)
class Assassin(Hero):
    # Lập trình viên quên ghi đè use_ultimate(), tự chế ra hàm mới
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN LỖI RUNTIME ---
print("--- LOADING TRẬN ĐẤU ---")
# Việc khởi tạo Sát Thủ diễn ra trót lọt, không hề có cảnh báo nào!
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism)
for hero in team_heroes:
    hero.use_ultimate()