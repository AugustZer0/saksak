from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from core import security

from domains.member.repository import MemberRepository
from domains.member.schemas import SignUpRequest
from domains.member.model import Member




class MemberService:
    def __init__(self, session: AsyncSession, member_repo: MemberRepository):
        self.session = session
        self.member_repo = member_repo

    async def signup(self, request: SignUpRequest) -> Member:

        # 이메일 중복 체크
        if await self.member_repo.get_member_by_email(request.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail="이미 존재하는 이메일입니다."
                )

        # 닉네임 중복 체크
        if await self.member_repo.get_member_by_nickname(request.nickname):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail="이미 존재하는 닉네임입니다."
                )
        

        phone_hash = security.hash_phone(request.phone)
        if await self.member_repo.get_member_by_phone(phone_hash):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail="이미 존재하는 전화번호입니다."
                )

        password_hash = security.hash_password(request.password)

        member = Member(
            email=request.email,
            password=password_hash,
            nickname=request.nickname,
            name=request.name,
            birth=request.birth,
            phone=security.encrypt_phone(request.phone),
            phone_hash=phone_hash
        )
        
        try:
            await self.member_repo.create_member(member)
            await self.session.commit()
        except IntegrityError as e:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="이미 가입된 정보가 있습니다.",
            ) from e
        
        return member
