import datetime
import os

# import sys
from dotenv import load_dotenv
from peewee import CharField, IntegerField, Model, TextField, TimestampField
from playhouse.db_url import connect

# .envの読み込み
load_dotenv(override=True)

# データベースへの接続
# db = SqliteDatabase("peewee_db.sqlite")
db = connect(os.environ.get("DATABASE"))
# db = connect(os.environ.get("DATABASE") or "sqlite://peewee_db.sqlite")


# メッセージのモデル
class Message(Model):

    id = IntegerField(primary_key=True)
    user = CharField()
    content = TextField()
    pub_date = TimestampField(default=datetime.datetime.now)

    class Meta:
        database = db
        table_name = "messages"


db.create_tables([Message])
