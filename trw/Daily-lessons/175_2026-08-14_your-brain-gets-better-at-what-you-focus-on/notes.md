# Your Brain Gets Better at What You Focus On - IIIIIIIIIII (notes)

## The one idea
**Your brain becomes an expert at whatever you point it at: stare at problems and it gets great at finding problems, hunt for the exact broken piece and it gets great at finding fixes.** You change "I can't do this" the same way you fix a broken workflow: **not by arguing with yourself, but by collecting real proof, rep after rep.**

## Pointers
- **"Energy goes where focus goes."** Whatever you keep looking for, your brain gets better at spotting.
- **Problem-focused** reaction: something breaks and you think "this doesn't work", "the system is rubbish", "I don't know what I'm doing". Your brain then goes looking for **more evidence that there is a problem**, so you feel stuck and nothing gets fixed.
- **Solution-focused** reaction: you **dissect** (cut into small pieces and inspect each one) the problem and ask:
  - **What exactly failed?**
  - **Where did it fail?**
  - **What was the expected input?** (what should have gone in)
  - **What was the actual output?** (what really came out)
  - **What changed between the last step that worked and the one that broke?**
- **Narrow it down node by node.** Take the big system (the whole workflow) and split it into its parts (each node, meaning each box/step in the workflow) until you find the **origin** of the error.
- **Finding the exact source is already half the fix.** Often, while you are dissecting properly, **the solution shows itself**.
- Examples from the lesson: "the API is fine, but the **authentication** (the login/key check) is failing"; "the agent isn't stupid and the prompt is fine, but the agent is getting the **wrong context** (the wrong information fed in)". Now you have something you can actually work with.
- **Beliefs work the same way.** Many beliefs are just **conclusions you repeated so often they started to feel like facts** ("I can't do this", "I'm not good enough", "this doesn't work").
- Don't try to talk yourself into the opposite. **Go create real data.** It's not only the power of thought, it's the **power of action**.
- **Do the thing once, then repeat, repeat, repeat.** Each time you do something you thought you couldn't, your brain gets **a new piece of evidence**.
- **One win isn't enough.** After one win your brain says "I got lucky". **Repetition** turns luck into proof, and proof is what actually **changes the belief**.
- **Warning:** this works both ways. If you **keep doing things wrong**, you are training your brain to do them wrong. If you **focus on problems all day, you become extremely good at finding problems.**
- The recipe: **focus on solutions + massive action + repetition = what feels impossible now becomes easy after a few reps.**

## Explained like you're 15
Think of your brain like a sniffer dog at an airport. A sniffer dog gets amazing at finding whatever it's trained on. Train it on "this is broken, I'm useless" and every time something goes wrong it runs around barking "PROBLEM! PROBLEM!" It never finds the actual bag with the thing in it. It just barks at everything. That's the problem-focused mindset: lots of noise, no answer.

A well-trained dog works differently. It goes along the line of suitcases one at a time and sniffs each one until it finds the exact bag. That's what fixing a broken automation looks like. You don't yell "n8n is broken!". You go along the workflow one box at a time: is the data OK here? Yes. Here? Yes. Here? No, it's empty. Found it. Once the dog sits down next to the right bag, the job is mostly done. Opening it is the easy part.

Beliefs are trained the same way. A dog doesn't learn because you explain to it that it's a good dog. It learns from doing the search again and again and getting the treat when it finds the bag. Your brain is the same. Telling yourself "I'm good at this" does very little. Actually fixing a bug, then another, then another, gives your brain real treats, real evidence. After one find it thinks "lucky". After twenty it thinks "I'm the kind of person who finds these".

The catch: a dog that is rewarded for barking at nothing gets *better* at barking at nothing. So be careful what you practise. If every bug makes you panic and give up, you're practising panicking and giving up.

## The things to hunt
1. **Your first reaction when something breaks.** If your first thought is "this is rubbish / I can't do this", notice it, then switch to the five questions straight away.
2. **The exact failing node.** Never say "the workflow is broken". Name the one node (step) where the data first goes wrong.
3. **Expected vs actual.** For that node, write down what *should* have gone in and come out, and what *actually* did.
4. **What changed since it last worked.** A new credential, a renamed field, an edited prompt, an updated API? Check those first.
5. **"Stupid AI" that is really bad context.** Before rewriting a prompt, check what data the AI node is actually receiving.
6. **Beliefs you've never tested.** List the "I can't..." sentences you say about yourself, and pick one to collect real evidence against this week.
7. **Repeated wrong reps.** Anything you keep doing badly on autopilot (sloppy debugging, giving up after 10 minutes) is training you to be bad at it. Fix the habit, don't just repeat it.
8. **Wins you didn't count.** Write down every bug you fixed, so your brain has evidence it can't wave away as luck.
