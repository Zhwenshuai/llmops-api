from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, length


class CompletionReq(FlaskForm):
    query = StringField("query", validators=[DataRequired(message="用户的提问是必填的"),
                                             length(max=2000, message="用户的提问最大长度为2000")])
