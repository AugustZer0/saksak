from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from domains.member.schemas import SignUpRequest, SignUpResponse
from domains.member.service import MemberService
from domains.member.repository import MemberRepository
from core.database import get_db

router = APIRouter(prefix="/members", tags=["Members"])

def get_member_service(
        session: AsyncSession = Depends(get_db),
) -> MemberService:
    member_repo = MemberRepository(session)
    return MemberService(session, member_repo)

@router.post(
    "/signup",
    status_code=status.HTTP_201_CREATED,
    summary="회원가입",
    description="회원가입 API",
    response_model=SignUpResponse,
)
async def sign_up(
    request: SignUpRequest,
    member_service: MemberService = Depends(get_member_service),
    ) -> SignUpResponse:
    return await member_service.signup(request)