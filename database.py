from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///chat.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)

class Chat(Base):
    __tablename__ = "chat"
    id = Column(Integer, primary_key=True)
    message = Column(String)
    reply = Column(String)

Base.metadata.create_all(engine)

def save_chat(user_msg, bot_reply):
    session = Session()
    chat = Chat(message=user_msg, reply=bot_reply)
    session.add(chat)
    session.commit()
    session.close()
