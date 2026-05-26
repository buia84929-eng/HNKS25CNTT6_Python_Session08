check_name = False

while True:
    print(''' 
              +==================================================+
              |          HỆ THÔNG QUẢN LÝ NỘI DUNG TIKTOK        |
              +==================================================+
              |  1. Nhập và phân tích thông tin video            |
              |  2. Chuẩn hóa tên tài khoản                      |
              |  3. Kiểm tra tính hợp lệ của hashtag             |
              |  4. Tìm kiếm và thay thế từ khóa trong mô tả     |
              |  5. Thoát chương trình                           |
              +==================================================+
                ''')
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    match choice:
        case 1:
            name = input('Tên tài khoản người đăng video: ')
            title = input('Tiêu đề video: ')
            description = input('Mô tả video: ')
            hashtag_list = input('Danh sách hashtag, cách nhau bằng dấu phẩy: ')

            name = name.strip()
            title = title.strip().title()
            description = description.strip()
            hashtag_list = hashtag_list.strip()
            hashtag_count = len(hashtag_list.split(','))
            des_lower = description.lower()
            des_upper = description.upper()

            print('-------- HỆ THỐNG CHUẨN HÓA DỮ LIỆU --------')
            print(f'Tên tài khoản: {name}')
            print(f'Tiêu đề video: {title}')
            print(f'Mô tả video: {description}')
            print(f'Danh sách hashtag: {hashtag_list}')
            print(f'Số lượng danh sách: {hashtag_count}')
            print(f'Mô tả in thường: {des_lower}')
            print(f'Mô tả in hoa: {des_upper}')

            check_name = True

        case 2:
            if not check_name:
                print('Vui lòng nhập tên tài khoản trước khi chuẩn hóa')
                continue
            else:
                print(f'Tên tài khoản ban đầu: {name}')
                print(f'Tên tài khoản sau khi được chuẩn hóa: @{name.lower()}')

        case 3:
            if not check_name:
                print('Vui lòng nhập tên tài khoản và hashtag trước khi kiểm tra hastag')
                continue
            new_hashtag = input('Nhập tên hashtag cần kiểm tra: ')
            if not new_hashtag:
                print('Hashtag không được để trống')
            elif new_hashtag[0] != '#':
                print('Hashtag phải bắt đầu bằng ký tự #')
            elif ' ' in new_hashtag:
                print('Hashtag không được chứa khoảng trắng')
            elif len(new_hashtag) <= 2:
                print('Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #')
            elif not all(c.isalnum() or c == '_' for c in new_hashtag[1:]):
                print('Hashtag chỉ được chứa ký tự chữ cái, số và dấu gạch dưới')
            else :
                print('Hashtag hợp lệ')
                hashtag_list = hashtag_list + ',' + new_hashtag

        case 4:
            if not check_name:
                print('Vui lòng nhập tên tài khoản và mô tả video trước khi tìm kiếm và thay thế từ khóa')
                continue
            keyword = input('Nhập từ khóa cần tìm: ')
            replacement = input('Nhập từ khóa thay thế: ')
            new_description = description.replace(keyword, replacement)
            print(f'Mô tả video sau khi thay thế: {new_description}')

        case 5:
            print('Thoát chương trình')
            break
        
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại')
        

