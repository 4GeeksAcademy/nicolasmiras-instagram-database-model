from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List


db = SQLAlchemy()


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    posts: Mapped[List["Post"]] = relationship(back_populates="user")
    comments: Mapped[List["Comment"]] = relationship(back_populates="user")


    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "password": self.password,
            # do not serialize the password, its a security breach
        }
    

class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))
    photo_url: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    likes: Mapped[int] = mapped_column(nullable=False)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["User"] = relationship(back_populates="posts")

    comments: Mapped[List["Comment"]] = relationship(back_populates="post")




    def serialize(self):
        return {
            "id": self.id,
            "text": self.text,
            "photo_url": self.photo_url,
            "likes": self.likes,
            # do not serialize the password, its a security breach
        }
    
    
class Comment(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["User"] = relationship(back_populates="comments")

    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Comment"] = relationship(back_populates="comments")



    def serialize(self):
        return {
            "id": self.id,
            "text": self.text,
            # do not serialize the password, its a security breach
        }


class Follows(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)

    id_follower: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    id_followed: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)

    follower: Mapped["User"] = relationship("User", foreign_keys=[id_follower])
    followed: Mapped["User"] = relationship("User", foreign_keys=[id_followed])


    def serialize(self):
        return {
            "id": self.id,
            # do not serialize the password, its a security breach
        }




