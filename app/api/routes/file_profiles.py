from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.data_access.files.file_profiler import FileProfiler
from app.schemas.file_profile_schema import FileProfilesResponse

router = APIRouter()


def get_file_profiler() -> FileProfiler:
    return FileProfiler()


@router.get("/data/files/profile", response_model=FileProfilesResponse)
def get_file_profiles(
    settings: Settings = Depends(get_settings),
    file_profiler: FileProfiler = Depends(get_file_profiler),
) -> FileProfilesResponse:
    return FileProfilesResponse(profiles=file_profiler.profile_many(settings.csv_file_paths))
