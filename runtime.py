

from typing import Generator


class Command():
    pass

class Task():
    def start(self) -> Generator[Command]:
        return None
    pass

class Done(Task):
    def __init__(self, value):
        self.value = value

class Continue():
    pass

class Do(Command):
    def __init__(self, t: Task):
        self.todo = t

    def get(self) -> Task:
        return self.todo

class FiveTimes(Task):
    def start(self) -> Generator[Command]:
        def g():
            print("Going to continue (1)")
            yield Continue()
            print("Going to continue (2)")
            yield Continue()
            print("Going to continue (3)")
            yield Continue()
            print("Going to done")
            yield Done(56)
        return g()
            
def gener():
    print("Before the first yield")
    ft = yield Do(FiveTimes())
    print(f"{ft=}")
    yield Done(None)


def main():
    g = gener()

    tasks = [(g, None)]
    waiting = {}

    while len(tasks):
        #print(f"Selecting task from: {tasks=}")
        # Get the first task.
        (task, input) = tasks[0]

        print(f"{input=}")
        # Remove the first task.
        tasks = tasks[1:]
        #print("About to execute task ...")
        if input != None:
            result = task.send(input)
        else:
            result = next(task, input)

        match result:
            case Do(todo=todo):
                #print("Being asked to do something")
                doer = todo.start()
                # We have to get it started.
                tasks.append((doer, None))
                # Mark who is waiting for it.
                waiting[doer] = task
            case Continue():
                # just put the task back into the queue, it's not done yet.
                #print("Being asked to continue")
                tasks.append((task, None))
            case Done(value=value):
                #print("Task is done")
                # Check to see if someone is waiting ...
                if task in waiting:
                    #print(f"Found a waiting task ({value=}).")
                    waiter = waiting[task]
                    tasks.append((waiter, value))
            case _:
                #print("Task is not done")
                pass
        print(f"Remaining tasks: {tasks=}")
    pass

main()