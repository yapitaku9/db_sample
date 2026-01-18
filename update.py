from db_config import Message
from read_all import display_all_messages


def update_message():
    display_all_messages()

    msg = Message.get_by_id(3)
    msg.user = "Bob Dylan"
    msg.save()

    display_all_messages()


if __name__ == "__main__":
    update_message()
