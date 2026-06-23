from abc import ABC, abstractmethod


class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = int(base_hp)

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseCharacter):
            return NotImplemented
        return int(self.base_hp + other.base_hp)


class MagicalStance:
    def attack_enemy(self):
        return 150.0


class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = float(strength)

    def attack_enemy(self):
        return self.strength * 2.5


class Spellblade(Warrior, MagicalStance):
    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magic_damage = MagicalStance.attack_enemy(self)
        return physical_damage + magic_damage


class VolcanoZone:
    def activate_buff(self, character):
        character.strength *= 1.2
        print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")


def apply_battleground_effect(environment, character):
    if not hasattr(environment, "activate_buff"):
        raise AttributeError("Môi trường không có phương thức activate_buff(character).")
    environment.activate_buff(character)


def print_menu():
    print("\n===== RPG CHARACTER CORE CLI =====")
    print("1. Khởi tạo ma kiếm sĩ Spellblade")
    print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
    print("3. Thoát")
    print("==================================")


def show_mro(character):
    mro_names = [
        cls.__name__
        for cls in character.__class__.__mro__
        if cls.__name__ != "ABC"
    ]
    print(f"[MRO Architecture]: {' -> '.join(mro_names)}")


def main():
    current_hero = None

    while True:
        print_menu()
        choice = int(input("Chọn chức năng (1-3): "))

        match choice:
            case 1:
                try:
                    print("\n--- KHỞI TẠO MA KIẾM SĨ SPELLBLADE ---")
                    hp = int(input("Nhập lượng máu cơ bản (HP): "))
                    strength = float(input("Nhập chỉ số sức mạnh (Strength): "))
                    current_hero = Spellblade(hp, strength)
                    total_hp = current_hero + current_hero

                    print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
                    show_mro(current_hero)
                    print(f"[Overloading __add__]: Tổng HP tích luỹ khi góp đội hình: {total_hp}")
                except ValueError:
                    print("Dữu liệu không hợp lệ. HP phải là số nguyên, Strength phải là số.")

            case 2:
                if current_hero is None:
                    print("Lỗi: chưa tạo nhân vật. Vui lòng chọn chức năng 1 trước.")
                    continue

                total_damage = current_hero.attack_enemy()
                print("\n--- THI THIẾT KẾ GIAO TRANH & DUCK TYPING ---")
                print(f"[Đa hình] Spellblade vung kiếm ma thuật gây tổng sát thương: {total_damage} DMG")

                volcano_zone = VolcanoZone()
                apply_battleground_effect(volcano_zone, current_hero)

            case 3:
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
