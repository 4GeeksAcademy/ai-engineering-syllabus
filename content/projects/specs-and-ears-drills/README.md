# Specs and EARS Drills

<!-- hide -->

By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

[![build by developers](https://img.shields.io/badge/build_by-Developers-blue)](https://4geeks.com)
[![4Geeks Academy](https://img.shields.io/twitter/follow/4geeksacademy?style=social&logo=x)](https://x.com/4geeksacademy)

_Estas instrucciones están [disponibles en español](./README.es.md)._

**Before you start**: 📗 [Read the instructions](https://4geeks.com/lesson/how-to-start-a-project) on how to start a coding project.

> We need you! These exercises are built and maintained collaboratively by people like you. If you find a bug 🐞 or a typo, please contribute and/or report it.

<!-- endhide -->

---

## 🎯 Your challenge

**Lince** is a group of small veterinary clinics. Its reception receives 80 calls a day, and an agent is going to build a program to book appointments. Abril, from the reception, wrote what they need:

> "The confirmation should arrive fast. And tell people before their appointment, because they forget it."

The agent did exactly that. The confirmation arrived in 4 minutes, and the reminder, ten minutes before the appointment. Was it wrong? Nobody can say it: "fast" and "before" don't have a number.

An agent doesn't ask much. When something is missing, it **decides for you**, and you find out when it's already done. In these five drills you'll practice how to decide it first, in writing.

| | Requirement | Can you check it? |
| --- | --- | --- |
| ❌ | The confirmation should arrive fast | No. For whom? How fast? |
| ✅ | When a person books an appointment, the system shall send a confirmation in 1 minute or less | Yes. With a clock |

The second one is written in **EARS**, a way to write requirements with five patterns:

| Pattern | When you use it | How it begins |
| ------- | --------------- | ------------- |
| `always` | It's always true | **The** system **shall**... |
| `event` | Something happens | **When** ..., the system **shall**... |
| `state` | While something is true | **While** ..., the system **shall**... |
| `unwanted` | Something goes wrong | **If** ..., **then** the system **shall**... |
| `optional` | Only some places have it | **Where** ..., the system **shall**... |

### What you'll see at the end

```text
$ uv run check.py
Drill 1: ok
Drill 2: ok
Drill 3: ok
Drill 4: ok
Drill 5: ok

This only checks the form. Another person has to say if it's good.
```

The last line is serious. `check.py` knows if a requirement begins with `When`. It doesn't know if the idea is good. For that, you need a classmate.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **GitHub Codespaces (recommended):** click _Code → Codespaces → Create codespace on main_.
   - **On your computer:** clone it and open the folder in your editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Download the drills. If a command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/specs-and-ears-drills/starter) and download the files from there:

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/specs-and-ears-drills/starter/check.py"
   curl --create-dirs -o "drills/#1.md" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/specs-and-ears-drills/starter/en/{1-ears,2-scope,3-spec-plan-tasks,4-change,5-method}.md"
   ```

4. Check that everything works. For now, almost everything is `to fix`:

   ```bash
   uv run check.py
   ```

5. Make a first commit:

   ```bash
   git add .
   git commit -m "chore: add the drills"
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Write inside each file of `drills/`. Don't change the tables or the format of the lines that begin with `- **R1**` or `- [ ] **T1**`, because `check.py` needs them. You can write in English or in Spanish: it also understands `Cuando ..., el sistema debe`.

After each drill, run `uv run check.py` and make a commit.

### Drill 1: From vague to EARS

- [ ] In `1-ears.md`, turn 10 sentences of the reception into 10 requirements, two of each pattern
- [ ] Decide the data that is missing: a number, a time, a person
- [ ] Each requirement has **one** `shall`. If you need two, there are two requirements

**Expected output:** `Drill 1: ok`, and no requirement with words such as "fast" or "easy".

### Drill 2: What stays out

- [ ] In `2-scope.md`, decide what goes in a first version of two weeks: `must`, `could` or `won't`
- [ ] There are **4 musts at most**. Each decision has a reason that talks about the goal: fewer calls

**Expected output:** a scope that you can defend in front of the person who proposed the idea that you left out.

> Note: `won't` is the most useful column. An agent that doesn't know what is out will build it, because it seems useful.

### Drill 3: Spec, plan or task

- [ ] In part A of `3-spec-plan-tasks.md`, say if each one of the 12 sentences is a `spec`, a `plan` or a `task`
- [ ] In part B, write between 3 and 5 tasks for a requirement. Each one cites its requirement and says how to check it

**Expected output:** tasks that you could give to an agent one by one, and know if each one is finished.

### Drill 4: The change

- [ ] In `4-change.md`, the spec is finished and all its tasks are done. Then a message arrives with two changes
- [ ] Edit **the spec first**, then the tasks: `[ ]` for the ones that are done again and for the new ones, `[x]` for the ones that stay
- [ ] Complete the record: which requirements change, which tasks are done again, and why the others aren't

**Expected output:** the spec describes the system of today, not the one of yesterday. If you only wrote a new task at the end, read R3 and R4 again.

### Drill 5: Which method?

- [ ] In `5-method.md`, choose for 6 situations how you would begin: with a spec (**SDD**), with a goal that can already be checked (**GDD**) or with a number that you want to improve (**ODD**)

**Expected output:** a method and a reason for each one.

> Note: SDD is a name that you'll find in many places. GDD and ODD don't have one single definition: here we use the one of the table in the drill.

### The review

- [ ] When `check.py` says `ok` in the five drills, exchange your repository with a classmate
- [ ] In a file called `REVIEW.md` of **your** repository, your classmate answers with one example for each question:

  1. Which requirement could two people build in two different ways?
  2. Which requirement has a number that isn't explained?
  3. Which `must` could wait? Which `won't` surprised you?
  4. Which task could you not check with what is written?
  5. After the change, is there something in the spec that is no longer true?

- [ ] Improve what the review found, and write under each answer what you changed. If you don't agree, write why

**Expected output:** at least two improvements that `check.py` couldn't ask you for.

⚠️ **IMPORTANT:** Write your answer first, and then ask the agent for questions, not for the solution. For example: `You're going to build this spec. Which questions would you have to ask me? Don't rewrite anything.` The agent can propose, but you decide, and you answer for what is written.

> Note: In class you will probably finish drills 1 and 2. For the review you need another person: agree on a time.
>
> Note: `check.py` can be wrong. A word such as "many" can be right inside a name. If that happens, use another word.

---

## ✅ What We Will Evaluate

- [ ] `uv run check.py` says `ok` in the five drills, and `check.py` hasn't changed
- [ ] The 10 requirements use the pattern that fits their sentence, and each one can be checked with a number, a time or a visible result
- [ ] There are 4 musts at most, and the reasons talk about the goal
- [ ] Each task cites its requirement and says how to check it
- [ ] After the change, the spec is up to date, and the record explains which tasks are done again and which ones aren't
- [ ] `REVIEW.md` has the answers of another person and at least two improvements

> Note: There is no single right answer. Two people can decide different numbers and both be right.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that the folder `drills/` and `REVIEW.md` are there.
2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.
3. **Submit it on 4Geeks.com.** On this project's page, click the **paper plane** button in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
