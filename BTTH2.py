

list_music = []


while True:
    choice = input(f"""
        {"="*50}
                  MENU QUẢN LÝ DANH SÁCH PHÁT
        {"="*50}
        1. Thêm bài hát vào danh sách
        2. Xem danh sách phát
        3. Xóa bài hát khỏi danh sách
        4. Sắp xếp và trích xuất danh sách
        5. Thoát chương trình
        {"="*50}
        Mời bạn chọn chức năng (1-5) : """)

    if not choice.isdigit():
        print("Lựa chọn phải nhập đúng dạng số!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            music_name = input("Nhập tên bài hát cần thêm: ").strip()

            if music_name == "":
                print("Tên bài hát không được để trống!")
                continue

            while True:
                choose = (input("""
                    --- THÊM BÀI HÁT ---
                    1. Thêm vào cuối danh sách
                    2. Chèn vào vị trí cụ thể
                    0. Thoát MENU con
                    Nhập lựa chọn:"""))
                
                if not choose.isdigit():
                    print("Lựa chọn phải là số!")
                    continue

                choose = int(choose)

                match choose:
                    case 1:
                        list_music.append(music_name)
                        print("Đã thêm thành công vào Cuối danh sách!")
                        print(f"Số lượng bài hát: {len(list_music)}")

                        break
                    case 2:
                        index = (input("Nhập vị trí (INDEX) cần chèn vào danh sách: "))
                        if not index.isdigit():
                            print("INDEX phải là số!")
                            continue

                        index = int(index)

                        if index < 0 or index > len(list_music):
                            print("Vị trí chèn không hợp lệ!")
                            continue

                        list_music.insert(index, music_name)
                        print("Đã CHÈN thành công vào danh sách!")
                        print(f"Số lượng bài hát: {len(list_music)}")

                        break
                    case 0:
                        print("Thoát MENU con...")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ! ")
        case 2:
            if len(list_music) == 0:
                print("Danh sách nhạc đang trống!")
            else:
                print("\n--- DANH SÁCH NHẠC ---")
                for index, value in enumerate(list_music, start=1):
                    print(f"{index}. {value}")

                print(f"Tổng số bài hát: {len(list_music)}")
        case 3:
            while True:
                choose = input("""
                    --- XÓA BÀI HÁT ---
                    1. Xóa theo tên bài hát
                    2. Xóa theo số thứ tự
                    0. Thoát MENU xóa
                    Nhập lựa chọn: """)
                
                if not choose.isdigit():
                    print("Lựa chọn phải là số!")
                    continue

                choose = int(choose)

                match choose:
                    case 1:
                        music_name = input("Nhập tên bài hát muốn xóa: ").strip()

                        found = False
                        for music in list_music:
                            if music_name == music:
                                found = True
                                list_music.remove(music_name)
                                print(f"Đã xóa bài hát {music_name} khỏi danh sách")
                                break
                        
                        if found == False:
                            print("Không tìm thấy bài hát bạn vừa nhập để XÓA!")
                            continue
                    case 2:
                        index_music = (input("Nhập vị trí bài hát muốn XÓA: "))
                        if not index_music.isdigit():
                            print("Vị trí nhập phải là số!")
                            continue

                        index_music = int(index_music)

                        index_music -= 1
                        
                        if index_music < 0 or index_music >= len(list_music):
                            print("vị trí nhập không tồn tại!")
                            continue

                        music_pop = list_music.pop(index_music)
                        print(f"Đã xóa bài hát {music_pop} khỏi danh sách ")
                    case 0:
                        print("Đang thoát MENU Xóa...")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ! Vui lòng chọn chức năng (1-2):")
        case 4:
            while True:
                choose = input("""
                    --- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
                    1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
                    2. Hiển thị 3 bài hát đầu tiên
                    0. Thoát MENU xóa
                    Nhập lựa chọn: """)
                
                if not choose.isdigit():
                    print("Lựa chọn phải là số!")
                    continue

                choose = int(choose)

                match choose:
                    case 1:
                        if len(list_music) == 0:
                            print("Danh sách hiện đang trống!")
                        else:
                            list_music.sort()
                            for music in list_music:
                                print(music)
                    case 2:
                        if len(list_music) == 0:
                            print("Danh sách hiện đang trống!")
                        else:
                            for music in list_music[:3]:
                                print(music)
                    case 0:
                        print("Thoát MENU con...")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ! Vui lòng nhập (1-2): ")
        case 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại (1-5):")