// apps/api/prisma/seed.ts
import { PrismaClient, Role, Level, InteractionEvent } from '@prisma/client';
import * as bcrypt from 'bcryptjs';

const prisma = new PrismaClient();

async function main() {
  const passwordHash = await bcrypt.hash('Password123!', 10);

  const instructor = await prisma.user.upsert({
    where: { email: 'instructor@lms.local' },
    update: {},
    create: {
      email: 'instructor@lms.local',
      password: passwordHash,
      name: 'Dr. Maya Lin',
      role: Role.INSTRUCTOR,
      targetSkills: ['System Design', 'Machine Learning'],
    },
  });

  const student = await prisma.user.upsert({
    where: { email: 'student@lms.local' },
    update: {},
    create: {
      email: 'student@lms.local',
      password: passwordHash,
      name: 'Aarav Sharma',
      role: Role.STUDENT,
      targetSkills: ['Python', 'FastAPI', 'PostgreSQL', 'Docker', 'Recommender Systems'],
    },
  });

  const skillNames = [
    'Python',
    'FastAPI',
    'PostgreSQL',
    'Docker',
    'Recommender Systems',
    'React',
    'TypeScript',
    'Machine Learning',
  ];

  const skillsMap = new Map<string, { id: string; name: string }>();
  for (const name of skillNames) {
    const skill = await prisma.skill.upsert({
      where: { name },
      update: {},
      create: { name },
    });
    skillsMap.set(name, skill);
  }

  const courseSeed = [
    {
      id: 'course-python-ml',
      title: 'Applied Python & Machine Learning Foundations',
      subtitle: 'Vectors, similarity search, and model evaluation',
      description: 'Learn NumPy, pandas, scikit-learn, TF-IDF similarity, and evaluation metrics.',
      level: Level.BEGINNER,
      tags: ['python', 'ml', 'tfidf', 'data-science'],
      thumbUrl: 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=800',
      skillNames: ['Python', 'Machine Learning'],
      lessonTitle: 'TF-IDF & Cosine Similarity Basics',
      durationS: 200,
    },
    {
      id: 'course-reco-systems',
      title: 'Building Hybrid Course & Product Recommenders',
      subtitle: 'Content-based, co-occurrence, and skill-gap ranking',
      description: 'Design hybrid recommenders combining TF-IDF item similarity, co-occurrence, and skill gaps.',
      level: Level.INTERMEDIATE,
      tags: ['recommender', 'fastapi', 'python', 'ranking'],
      thumbUrl: 'https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?w=800',
      skillNames: ['Recommender Systems', 'FastAPI', 'Python'],
      lessonTitle: 'Hybrid Candidate Generation & Ranking',
      durationS: 240,
    },
    {
      id: 'course-postgres-prisma',
      title: 'PostgreSQL Modeling & Prisma Performance',
      subtitle: 'Indexes, transactions, and clean relational schemas',
      description: 'Master relational modeling, composite indexes, foreign keys, and query performance in Postgres.',
      level: Level.INTERMEDIATE,
      tags: ['postgresql', 'prisma', 'sql', 'backend'],
      thumbUrl: 'https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=800',
      skillNames: ['PostgreSQL', 'TypeScript'],
      lessonTitle: 'Indexing & Transaction Integrity',
      durationS: 180,
    },
    {
      id: 'course-docker-microservices',
      title: 'Dockerizing Multi-Service APIs & Workers',
      subtitle: 'Containers, healthchecks, and local orchestration',
      description: 'Package Node, Python, Redis, and search services cleanly with Docker Compose.',
      level: Level.INTERMEDIATE,
      tags: ['docker', 'containers', 'devops', 'microservices'],
      thumbUrl: 'https://images.unsplash.com/photo-1605745341112-85968b19335b?w=800',
      skillNames: ['Docker', 'FastAPI'],
      lessonTitle: 'Multi-Stage Builds & Compose Networks',
      durationS: 220,
    },
  ];

  for (const c of courseSeed) {
    const course = await prisma.course.upsert({
      where: { id: c.id },
      update: {
        title: c.title,
        subtitle: c.subtitle,
        description: c.description,
        level: c.level,
        tags: c.tags,
        thumbUrl: c.thumbUrl,
        skills: {
          set: c.skillNames.map((n) => ({ id: skillsMap.get(n)!.id })),
        },
      },
      create: {
        id: c.id,
        title: c.title,
        subtitle: c.subtitle,
        description: c.description,
        level: c.level,
        tags: c.tags,
        thumbUrl: c.thumbUrl,
        authorId: instructor.id,
        skills: {
          connect: c.skillNames.map((n) => ({ id: skillsMap.get(n)!.id })),
        },
      },
    });

    const lesson = await prisma.lesson.upsert({
      where: { courseId_order: { courseId: course.id, order: 1 } },
      update: { title: c.lessonTitle, durationS: c.durationS },
      create: {
        courseId: course.id,
        title: c.lessonTitle,
        videoUrl: 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4',
        contentMd: `### ${c.lessonTitle}\n\nWatch the lesson and complete at least **90%** to mark it done, then pass the quiz.`,
        order: 1,
        durationS: c.durationS,
      },
    });

    const existingQuiz = await prisma.quiz.findFirst({ where: { courseId: course.id } });
    if (!existingQuiz) {
      await prisma.quiz.create({
        data: {
          courseId: course.id,
          lessonId: lesson.id,
          title: `${c.title} — Checkpoint Quiz`,
          passPct: 70,
          items: [
            {
              q: `Which topic is central to "${c.title}"?`,
              options: [c.lessonTitle, 'Static HTML only', 'Manual floppy disks', 'None'],
              answerIndex: 0,
            },
            {
              q: 'Why combine multiple recommendation signals?',
              options: [
                'Improves recall, cold-start coverage, and relevance',
                'Disables filtering',
                'Removes database indexes',
                'Increases latency intentionally',
              ],
              answerIndex: 0,
            },
          ],
        },
      });
    }
  }

  await prisma.interaction.createMany({
    data: [
      { userId: student.id, courseId: 'course-python-ml', event: InteractionEvent.VIEW },
      { userId: student.id, courseId: 'course-python-ml', event: InteractionEvent.ENROLL },
      { userId: student.id, courseId: 'course-python-ml', event: InteractionEvent.FINISH_LESSON },
      { userId: instructor.id, courseId: 'course-python-ml', event: InteractionEvent.ENROLL },
      { userId: instructor.id, courseId: 'course-reco-systems', event: InteractionEvent.ENROLL },
    ],
    skipDuplicates: true,
  });

  console.log('Seed completed successfully.');
}

main()
  .catch((err) => {
    console.error(err);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });