from fastapi import APIRouter

from app.database import users_collection


router = APIRouter(
    prefix="/stats",
    tags=["Statistics"],
)


@router.get("/count")
def get_total_users():
    total = users_collection.count_documents({
        "is_deleted": False
    })

    return {
        "total_users": total
    }


@router.get("/average-age")
def get_average_age():
    pipeline = [
        {
            "$match": {
                "is_deleted": False
            }
        },
        {
            "$group": {
                "_id": None,
                "average_age": {
                    "$avg": "$age"
                }
            }
        }
    ]

    result = list(users_collection.aggregate(pipeline))

    average_age = (
        round(result[0]["average_age"], 2)
        if result
        else 0
    )

    return {
        "average_age": average_age
    }


@router.get("/top-cities")
def get_top_cities():
    pipeline = [
        {
            "$match": {
                "is_deleted": False
            }
        },
        {
            "$group": {
                "_id": "$city",
                "count": {
                    "$sum": 1
                }
            }
        },
        {
            "$sort": {
                "count": -1
            }
        },
        {
            "$limit": 3
        }
    ]

    results = list(users_collection.aggregate(pipeline))

    cities = [
        {
            "city": item["_id"],
            "count": item["count"],
        }
        for item in results
    ]

    return {
        "cities": cities
    }