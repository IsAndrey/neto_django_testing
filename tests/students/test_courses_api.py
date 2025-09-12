import pytest
from rest_framework.test import APIClient
from model_bakery import baker
from django.urls import reverse

from students.models import Course


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def course_factory():
    def factory(*args, **kwargs):
        return baker.make('students.Course', *args, **kwargs)

    return factory

@pytest.fixture
def course_url():
    return reverse(viewname='courses-list')

def test_example():
    assert True, "Just test example"


@pytest.mark.django_db
def test_using_course(course_factory):
    course = course_factory()
    assert isinstance(course, Course)


def check_course(course, data):
    assert isinstance(course, Course)
    assert isinstance(data, dict)
    assert 'id' in data.keys()
    assert 'name' in data.keys()
    assert course.id == data['id']
    assert course.name == data['name']


@pytest.mark.django_db
def test_retrive(client, course_factory, course_url):
    # Arrange
    course = course_factory()
    url = course_url + str(course.id) + '/'
    # Act
    response = client.get(url)
    # Assert
    assert response.status_code == 200
    data = response.json()
    check_course(course, data)


@pytest.mark.django_db
def test_list(client, course_factory, course_url):
    # Arrange
    courses = course_factory(_quantity=2)
    # Act
    response = client.get(course_url)
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(courses) == len(data)
    sorted_data = sorted(data, key=lambda ids: [d['id'] for d in data])
    for i, course_data in enumerate(sorted_data):
        check_course(courses[i], course_data)