# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline:
    # 1. Create a small async function that doubles one number.
    # 2. Create one task for each number in the list.
    # 3. Use asyncio.gather() to run all tasks concurrently.
    # 4. Return the collected results.
    async def double_one(n):
        return n * 2

    results = await asyncio.gather(
        *(double_one(n) for n in numbers)
    )

    return results


async def fastest(jobs):
    # Outline:
    # 1. Create an async function that runs one job.
    # 2. Make it sleep for the job's delay.
    # 3. Return the job's label.
    # 4. Create tasks for every job.
    # 5. Use asyncio.as_completed() to check jobs as they finish.
    # 6. Return the label of the first completed job.

    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [
        asyncio.create_task(run_job(label, delay))
        for label, delay in jobs
    ]

    for task in asyncio.as_completed(tasks):
        result = await task
        return result


def echo_once(host, port, message):
    # Outline:
    # 1. Create a TCP socket.
    # 2. Connect to the server.
    # 3. Encode and send the message.
    # 4. Receive the response.
    # 5. Decode and return the response.
    # 6. Close the socket.

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()


def main():
    # PART 1: Test gather_doubled
    numbers = [1, 2, 3, 4]
    result = asyncio.run(gather_doubled(numbers))
    print("Part 1:", result)

    # PART 2: Test fastest
    jobs = [
        ("Pizza", 4),
        ("Burger", 1),
        ("Pasta", 3)
    ]
    result = asyncio.run(fastest(jobs))
    print("Part 2:", result)

    # PART 3: Test echo_once
    # Requires an echo server already running on localhost:5000.
    # result = echo_once("localhost", 5000, "Hello!")
    # print("Part 3:", result)


if __name__ == "__main__":
    main()
