import models

def create_task(db, task):

    new_task = models.Task(
        title=task.title,
        description=task.description,
        status=task.status
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def get_tasks(db):

    return db.query(models.Task).all()


def update_task(db, task_id, task):

    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if db_task:

        db_task.title = task.title
        db_task.description = task.description
        db_task.status = task.status

        db.commit()
        db.refresh(db_task)

    return db_task


def delete_task(db, task_id):

    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if db_task:

        db.delete(db_task)
        db.commit()

    return db_task