from fastapi import FastAPI, Path, Body, status, HTTPException, Depends
from enum import Enum
from pydantic import BaseModel, EmailStr
from typing import Annotated, Any
from enum import IntEnum

app = FastAPI()

class FirstName(str, Enum):
    teamer = "teamer"
    john = "John"
    becky = "Becky"

class User(BaseModel):
    first_name: str
    last_name: str
    age: int
    favorite_food: str
    custom_message: str | None = None

    model_config = {
        "json_schema_extra": {
            "example":
                {
                    "first_name": "teamer",
                    "last_name": "tibebu",
                    "age": 21,
                    "favorite_food": "shirro",
                },
            "description": "This is a User Payload"
        }
    }

class UserTestIn(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserTestOut(BaseModel):
    username: str
    email: EmailStr

class Statuses(IntEnum):
    CREATED = 201
    OK = 200
    NOT_FOUND = 404
    ISE = 500
    UNAUTHORIZED = 401
    UNAUTHENTICATED = 403

def test_depend(value1: int, value2: int) -> str:
    if value1 == value2:
        return f'{value1} equals {value2}'
    else:
        return f'{value1} does not equal {value2}'

TestDepends = Annotated[str, Depends(test_depend)]

@app.post("/equality/{value1}/{value2}")
async def equality(value1: int, value2: int, result: TestDepends) -> str:
    return result


@app.post("/user/", response_model=UserTestOut, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserTestIn) -> Any:
    if user.username != "teamer":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Username not allowed", headers={"X-Error": "Beep Boop"})
    return user

@app.post("/user/create_user")
async def create_user(user: User):
     user.custom_message = "This is a special message."
     return user

@app.get("/")
async def root() -> list[str | int | list[dict | str]]:
    return ['one', 9, ['test', {'one': 'two'}]]

@app.get('/look/{age}/{first_name}')
def haha(age: int, first_name: Annotated[str, Path(description='The ID of the item to get')]) -> str:
    if first_name:
        return f'Hello, {age} {first_name}'
    else:
        return f'Hello, {age}'

@app.get('/hi/{first_name}/{last_name}')
async def hi(first_name: FirstName, last_name: str) -> dict | str:
    if first_name is FirstName.teamer:
        return {"first_name": first_name, 'last_name': last_name}
    return f'Hello, {first_name} {last_name}'

@app.get('/test_query_params/{greeting}')
async def test_query_params(greeting: str, favorite: str | None = None, age: int | None = None) -> str:
    if age is None:
        return greeting
    else:
        return f'Hello, {age} {greeting}'


def print_hi(first_name:str, last_name:str):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {first_name + ' ' + last_name}')  # Press F9 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    first_name = input('First Name ---> ')
    last_name = input('Last Name ---> ')
    print_hi(first_name, last_name)
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
