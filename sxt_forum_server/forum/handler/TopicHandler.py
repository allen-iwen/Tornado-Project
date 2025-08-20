from enum import IntEnum
from uuid import uuid4
import os

from forum.handler.BaseHandler import BaseHandler
from forum import manager
from forum.models import TopicModel,UserModel
from forum.wtforms import AddTopicForm
from forum.decorators import login_required_async
from config import settings

class GetManyTopicHandler(BaseHandler):
    async def get(self):
        # 从数据库中获取数据
        topics = await manager.execute(TopicModel.select().order_by(TopicModel.create_time.desc()))
        rs_data = {}
        data = []
        for topic in topics:
            # 把文章信息转成json
            t = topic.to_json()
            # 把用户信息转成json
            t['user'] = t.get('user').to_json()
            # 分割图片的地址
            if t.get('imgs')==None or t.get('imgs') == '' :
                t['imgs'] = None
            else:
                t['imgs'] = t.get('imgs').split(',')
            # 增加返回评论数
            t['comment_num'] = topic.comments.count()
            # 增加返回收藏数
            t['like_num'] = topic.collections.count()

            data.append(t)
        rs_data['code']=200
        rs_data['msg']='获取成功'
        rs_data['topics'] = data
        self.finish(rs_data)
    async def post(self):
        # 从前端获取传递来的过滤类型
        type_ = self.get_body_argument('type')
         # 从数据库中获取数据
        topics = await manager.execute(TopicModel.select().where(TopicModel.type_ == type_).order_by(TopicModel.create_time.desc()))
        rs_data = {}
        data = []
        for topic in topics:
            # 将topic对象转成json数据
            t = tran_topic(topic)
            data.append(t)
        rs_data['code']=200
        rs_data['msg']='获取成功'
        rs_data['topics'] = data
        self.finish(rs_data)

class GetOneTopicHandler(BaseHandler):
    async def post(self):
        rs_data = {}
        # 获取前端获取来的ID
        id = self.get_body_argument('id')
        # 获取数据
        topic = await manager.get(TopicModel,id = id)
        # 将topic对象转成json数据
        t = tran_topic(topic)
        # 传递给前端
        rs_data['code']=200
        rs_data['msg']='获取成功'
        rs_data['topic'] = t
        self.finish(rs_data)

def tran_topic(topic:TopicModel) -> dict:
    # 把文章信息转成json
    t = topic.to_json()
    # 把用户信息转成json
    t['user'] = t.get('user').to_json()
    # 分割图片的地址
    if t.get('imgs')==None or t.get('imgs') == '' :
        t['imgs'] = None
    else:
        t['imgs'] = t.get('imgs').split(',')
    return t


class AddTopicHandler(BaseHandler):
    @login_required_async
    async def post(self):
        rs_data ={}
        # 获取传递的数据,传递到Form
        topic_form = AddTopicForm(self.request.arguments)
        # 验证
        if topic_form.validate():
            # 验证成功，增加
            # 获取当前用户信息
            user = await manager.get(UserModel,id =self._user_id)
            # 生成一个唯一的ID
            id = uuid4().hex
            # 建立一个full_img_path
            img_path = []
            # 保存图片
            imgs = self.request.files.get('imgs',[])
            for i in imgs:
                # 获取文件名字
                file_name = f'{uuid4().hex}{os.path.splitext(i.get("filename"))[-1]}'
                # 获取文件全名
                full_path = os.path.join(settings.get('static_path'),'img',file_name)
                # 保存文件
                with open(full_path,'wb') as f:
                    f.write(i.get('body'))
                # 追加图片的路径到img_path
                img_path.append(f'/static/img/{file_name}')
            # 更新到topic对象里面去
            await manager.create(TopicModel,**topic_form.data, user = user,id = id,imgs=','.join(img_path))
            rs_data['code'] =200
            rs_data['msg'] = '发帖成功！'
        else:
            # 验证失败，数据不合法
            rs_data['code'] =500
            rs_data['msg'] = '发帖失败！'
        self.finish(rs_data)

class GetMyTopicHandler(BaseHandler):
    @login_required_async
    async def post(self):
        rs_data = {}
        # 通过user_id进行筛选获取帖子信息
        # topics = await manager.execute(TopicModel.select().where(TopicModel.user.id == self._user_id).order_by(TopicModel.create_time.desc())) 不能用
        topics = await manager.execute(TopicModel.select().join(UserModel).where(UserModel.id == self._user_id).order_by(TopicModel.create_time.desc()))
        # 将所有帖子信息转换成json<包含user信息>
        data = []
        for t in topics:
            d = tran_topic(t)
            data.append(d)
        # 响应前端
        rs_data['code'] = 200
        rs_data['msg'] ='获取个人帖子信息成功！'
        rs_data['topics'] = data
        self.finish(rs_data)