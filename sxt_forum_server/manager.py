# 负责启动项目
from tornado.ioloop import IOLoop
from forum import create_app,manager
from forum.models import *
from uuid import uuid4


def start_app():
    create_app()
    IOLoop.current().start()


def create_table():
    UserModel.create_table(True)
    TopicModel.create_table(True)
    CommentModel.create_table(True)
    CollectionModel.create_table(True)
    FollowModel.create_table(True)


async def create_data():
    # uuid
    await manager.create(UserModel,id=uuid4(),email='177@qq.com',password='123')


def test_redis_db():
    import redis
    client = redis.Redis(host='192.168.30.151', port=6379, db=0)
    client.set('name','bjsxt')
    print(client.get('name'))

def generate_code():
    from random import randint
    return randint(1000,9999)

if __name__ == "__main__":
    # start_app()
    # print(generate_code())
    # test_redis_db()

    create_table()
    # IOLoop.current().run_sync(create_data)