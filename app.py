from db_config import Message


def delete_message():
    id = input("削除したいメッセージIDを入力して下さい　＞　")
    msg = Message.get_by_id(id)
    msg.delete_instance()


def edit_message():
    id = input("編集したいメッセージIDを入力して下さい　＞　")
    new_msg = input("新しいメッセージを入力して下さい　＞　")
    msg = Message.get_by_id(id)
    msg.content = new_msg
    msg.save()


def main():

    # id 自動連番で用意される
    user = input("ユーザー名を入力して下さい　＞　")

    while True:
        # メッセージの一覧表示
        messages = Message.select()
        for msg in messages:
            print(f"\\q 処理終了\n
                \\e メッセージ編集\n
                \\d メッセージ削除\n
                {msg.id}, {msg.user}, {msg.content}, {msg.pub_date}")

        content = input("メッセージを入力して下さい　＞　")
        # pub_date 　デフォルトで現在の日付が入力される
        # バックスラッシュ２つで１つの意味
        if not content:
            break

        if content == "\\q":
            break

        if content == "\\e":
            edit_message()
            continue

        if content == "\\d":
            delete_message()
            continue
        # データベースに保存
        message = Message(user=user, content=content)
        message.save()


if __name__ == "__main__":
    main()
