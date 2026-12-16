Alright so this file is about the learning process of me through this project.

1- I have successfully added the requirements.txt file and initial set yup of the fast api project is done too.

2- Now we need to first decide the scope of the project and all the usecases and user flows of the user before getting into the coding.
Now I will start my adding the basic description of the project and then we will work our way to the relational database design, and then code all of that out for this project.
- Task and Habit Tracker FastAPI app, mostly focuses on the tasks created by user and maybe the habits that he wants to continue for a 100 days or n days. Now how to we do all that?
For tasks we can obviously create a new table and user can create tasks and we can check if he has completed that task or not. Simple right?

But for habits we need to come up with the smart way to pull similar thing off. Technical constraint here in the habits are that they have a contraint of period of time. We cannot simply create 100 similar tasks for habit under 1 user and if he doesn't do it, the data we have in tables is going to rot there and no even used. So we need to come up with a clever solution.

1- We dont have to maintain the whole missed logic from the backend we can only keep the check of the done logic. So ultimately if anything is missed, front-end can handle that. We will only share the done logs with the timestamps. That's 1 solutiuon that I have came up with