from typing import Optional
from fastapi import Query


@app.get("/courses/search")
def search_course(
    keyword: str = Query(
        ...,
        description="Từ khóa tìm kiếm theo mã hoặc tên khóa học"
    )
):
    result = [
        course
        for course in courses
        if keyword.lower() in course["name"].lower()
        or keyword.lower() in course["code"].lower()
    ]

    return result


@app.get("/courses/filter")
def filter_course(
    min_fee: Optional[int] = Query(
        None,
        description="Học phí tối thiểu"
    ),
    max_fee: Optional[int] = Query(
        None,
        description="Học phí tối đa"
    ),
    min_duration: Optional[int] = Query(
        None,
        description="Thời lượng tối thiểu (giờ)"
    ),
    max_duration: Optional[int] = Query(
        None,
        description="Thời lượng tối đa (giờ)"
    ),
):
    result = courses

    if min_fee is not None:
        result = [course for course in result if course["fee"] >= min_fee]

    if max_fee is not None:
        result = [course for course in result if course["fee"] <= max_fee]

    if min_duration is not None:
        result = [
            course
            for course in result
            if course["duration"] >= min_duration
        ]

    if max_duration is not None:
        result = [
            course
            for course in result
            if course["duration"] <= max_duration
        ]

    return result