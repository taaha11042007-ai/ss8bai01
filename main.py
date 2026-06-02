

username = ""
video_title = ""
description = ""
hashtags = []


def show_menu():
    print("\n+================================================+")
    print("|         HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |")
    print("+================================================+")
    print("| 1. Nhập và phân tích thông tin video           |")
    print("| 2. Chuẩn hóa tên tài khoản                     |")
    print("| 3. Kiểm tra tính hợp lệ của hashtag            |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả    |")
    print("| 5. Thoát chương trình                          |")
    print("+================================================+")


def normalize_username(account_name):
    account_name = account_name.strip().lower()

    if not account_name.startswith("@"):
        account_name = "@" + account_name

    return account_name


def validate_hashtag(hashtag):
    hashtag = hashtag.strip()

    if hashtag == "":
        return False, "Hashtag không được rỗng"

    if not hashtag.startswith("#"):
        return False, "Hashtag phải bắt đầu bằng ký tự #"

    if len(hashtag) < 2:
        return False, "Hashtag phải có ít nhất 2 ký tự"

    if " " in hashtag:
        return False, "Hashtag không được chứa khoảng trắng"

    hashtag_content = hashtag[1:]

    for char in hashtag_content:
        if not (char.isalnum() or char == "_"):
            return False, (
                "Hashtag chỉ được chứa chữ cái, "
                "chữ số hoặc dấu gạch dưới"
            )

    return True, "Hashtag hợp lệ"


def input_video_information():
    global username
    global video_title
    global description
    global hashtags

    username = input("Nhập tên tài khoản: ")

    # Edge Case 1
    if username.strip() == "":
        print("Tên tài khoản không được rỗng")
        return

    video_title = input("Nhập tiêu đề video: ")

    description = input("Nhập mô tả video: ")

    # Edge Case 2
    if description.strip() == "":
        print("Mô tả video không được rỗng")
        return

    hashtag_input = input(
        "Nhập danh sách hashtag (cách nhau bởi dấu phẩy): "
    )

    hashtags = []

    hashtag_list = hashtag_input.split(",")

    for hashtag in hashtag_list:
        hashtag = hashtag.strip()

        if hashtag != "":
            hashtags.append(hashtag)

    display_report()


def display_report():
    clean_username = username.strip()
    clean_title = video_title.strip().title()
    clean_description = description.strip()

    print("\n========== BÁO CÁO VIDEO ==========")

    print("Tên tài khoản:", clean_username)

    print("Tiêu đề:", clean_title)

    print("Mô tả:", clean_description)

    print("Độ dài mô tả:", len(clean_description))

    print("Số lượng từ:", len(clean_description.split()))

    print("Danh sách hashtag:", hashtags)

    print("Số lượng hashtag:", len(hashtags))

    print("Mô tả chữ thường:")
    print(clean_description.lower())

    print("Mô tả chữ hoa:")
    print(clean_description.upper())


def account_normalization():
    global username

    if username.strip() == "":
        print("Chưa có dữ liệu tài khoản")
        return

    print("\nTên tài khoản ban đầu:")
    print(username)

    print("\nTên tài khoản sau chuẩn hóa:")
    print(normalize_username(username))


def hashtag_validation():
    global hashtags

    hashtag = input("Nhập hashtag cần kiểm tra: ")

    is_valid, message = validate_hashtag(hashtag)

    if is_valid:
        print(message)
        hashtags.append(hashtag.strip())
        print("Đã thêm hashtag vào danh sách hiện tại")
    else:
        print(message)


def search_and_replace():
    global description

    if description.strip() == "":
        print("Chưa có mô tả video để tìm kiếm")
        return

    old_keyword = input("Nhập từ khóa cần tìm: ").strip()

    new_keyword = input("Nhập từ khóa thay thế: ").strip()

    count = description.count(old_keyword)

    if count > 0:

        description = description.replace(
            old_keyword,
            new_keyword
        )

        print("\nSố lần xuất hiện:", count)

        print("Mô tả sau khi thay thế:")
        print(description)

    else:
        print("Không tìm thấy từ khóa trong mô tả")




while True:

    show_menu()

    try:
        choice = int(
            input("Mời bạn chọn chức năng (1-5): ")
        )

    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:
        input_video_information()

    elif choice == 2:
        account_normalization()

    elif choice == 3:
        hashtag_validation()

    elif choice == 4:
        search_and_replace()

    elif choice == 5:
        print("Thoát chương trình")
        break