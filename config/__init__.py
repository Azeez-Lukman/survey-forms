import pymysql
from django.db.backends.base.base import BaseDatabaseWrapper

pymysql.install_as_MySQLdb()

# Allow MySQL 8.0.x with Django 6.1
BaseDatabaseWrapper.check_database_version_supported = lambda self: None
