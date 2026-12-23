a356eb03420884ba01d4a04615bf75fa001d185b

## Family: inventory-wrong-files

defect form: an inventory row answers "tracked" and "bulky" from files that are not the output the row names.

command:

```
grep -n -o -E -e 'eval-workspaces|design transcript|3 of 28' -- .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/producer-inventory.md
```

before:

```
12:design transcript
12:eval-workspaces
12:3 of 28
```

after:

```
12:design transcript
12:eval-workspaces
```

coupled sites: line 68 ("grader output of eval workspaces") names a different output and does not depend on this row.
