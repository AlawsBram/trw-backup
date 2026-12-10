# Puzzle #182

- author: Andrei N
- date: 2026-08-11
- msg_id: 01KZRPS6SRWKS551HM6RP71GYV

Puzzle me this #182: Today you are challenged to build a Background Job Queue & Worker System. Your goal is to let applications submit long-running tasks, process them safely in the background, and recover when jobs fail.

You must:

* Build a dashboard where users can create background jobs
* Support different job types such as Send Email, Generate Report, Process Image, and Import Data
* Give every job a unique job ID
* Store jobs in Supabase before processing begins
* Support Pending, Running, Completed, Retrying, Failed, and Cancelled states
* Create one or more workers that continuously claim available jobs
* Prevent two workers from processing the same job at the same time
* Allow multiple jobs to run concurrently
* Add High, Normal, and Low priority levels
* Process higher-priority jobs before lower-priority jobs
* Record when each job was created, started, and completed
* Track how long each job takes to execute
* Automatically retry failed jobs
* Increase the delay between each retry attempt
* Set a maximum number of retry attempts
* Move permanently failed jobs into a Dead Letter Queue
* Allow jobs in the Dead Letter Queue to be inspected and manually retried
* Allow Pending jobs to be cancelled before execution
* Detect workers that crash while processing a job
* Return abandoned jobs to the queue automatically
* Add configurable worker concurrency limits
* Add rate limits so one job type cannot consume every available worker
* Display active workers and which jobs they are currently processing
* Show queue depth for each priority level
* Store a complete execution history for every job
* Show basic metrics such as completion rate, failure rate, average processing time, retry count, and current queue size

Here's your clue: Do not treat a background job like a normal HTTP request. The user should be able to submit the task, receive a job ID immediately, and leave while workers process it separately. The difficult part is not running the function. It is making sure a worker can crash halfway through, another worker can take over, and the same job does not somehow execute three times because your queue developed trust issues.

