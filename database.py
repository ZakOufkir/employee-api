import jaydebeapi

JDBC_DRIVER = "org.h2.Driver"

DB_URL = "jdbc:h2:./employee_db"

USERNAME = "sa"
PASSWORD = ""

JAR_FILE = "./h2/h2-2.4.240.jar"


def get_connection():
    return jaydebeapi.connect(
        JDBC_DRIVER,
        DB_URL,
        [USERNAME, PASSWORD],
        JAR_FILE
    )