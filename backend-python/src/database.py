from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 도커 DB 연결 주소 (사용자명:비밀번호@호스트:포트/DB이름)
# Mac 로컬에서 도커로 띄운 DB에 접속하므로 localhost(127.0.0.1)를 사용합니다.
SQLALCHEMY_DATABASE_URL = "postgresql://stock_user:stock_password@localhost:5432/stock_game"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# DB에 만들어질 주식 테이블 구조 정의 (모델링)
class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, unique=True, index=True) # 회사명 (A, B, C, D, E)
    current_price = Column(Integer, default=10000)         # 현재 주가