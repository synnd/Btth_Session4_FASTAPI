from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
app = FastAPI()
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get('/courses')
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get('/courses/search')
def search_courses(mode: Optional[str]= None,category :Optional[str] = None ):
    filtered_courses = courses
    if mode :
        filtered_courses = [course for course in filtered_courses if  course['mode'] in mode]
        
    if category :
        filtered_courses =[course for course in filtered_courses if course['category'] in category]
        
    return filtered_courses

@app.get('/courses/{course_id}')
def get_course_by_id(course_id:int ):
    find_course = next((c for c in courses if c['id'] == course_id),None)
    if find_course:
        return {
            'message':"Tìm thấy khóa học",            
            'data': find_course
        }
    else:
        return {
            'message':"Không tìm thấy khóa học",            
        }