from db_config import Message


def create_message():
    # message = Message(user="Bob", content="My name is Bob!")
    # message.save()

    # Message.create(user="Tom", content="Hello Bob!")
    Message.create(user="Bob", content="Hello Tom!")


if __name__ == "__main__":
    create_message()
