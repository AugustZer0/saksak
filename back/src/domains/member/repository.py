from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domains.member.model import Member

class MemberRepository():
    def __init__(self, session: AsyncSession):
        self.session = session

    async def _get_one(self, *conditions) -> Member | None:
        result = await self.session.execute(select(Member).where(*conditions))
        return result.scalar_one_or_none()

    async def get_member_by_email(self, email: str) -> Member | None:
        return await self._get_one(Member.email == email)

    async def get_member_by_nickname(self, nickname: str) -> Member | None:
        return await self._get_one(Member.nickname == nickname)

    async def get_member_by_phone(self, phone_hash: str) -> Member | None:
        return await self._get_one(Member.phone_hash == phone_hash)

    async def create_member(self, member: Member) -> Member:
        self.session.add(member)
        await self.session.flush()
        return member