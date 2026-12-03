// apps/api/src/enrollments/enrollments.controller.ts
import { Body, Controller, Get, Param, Post, Req, UseGuards, NotFoundException } from '@nestjs/common';
import { IsBoolean, IsNumber, IsOptional, IsString, Min, IsArray } from 'class-validator';
import { EnrollStatus, InteractionEvent } from '@prisma/client';
import { PrismaService } from '../prisma/prisma.service';
import { JwtAuthGuard } from '../auth/jwt-auth.guard';

class ProgressDto {
  @IsString()
  lessonId!: string;

  @IsNumber()
  @Min(0)
  secondsWatched!: number;

  @IsOptional()
  @IsBoolean()
  completed?: boolean;
}

class SubmitQuizDto {
  @IsString()
  quizId!: string;

  @IsArray()
  answers!: number[];
}

@Controller('enrollments')
@UseGuards(JwtAuthGuard)
export class EnrollmentsController {
  constructor(private readonly prisma: PrismaService) {}

  @Get('me')
  async myEnrollments(@Req() req: { user: { sub: string } }) {
    return this.prisma.enrollment.findMany({
      where: { userId: req.user.sub },
      include: {
        course: { include: { skills: true, lessons: { orderBy: { order: 'asc' } } } },
        progresses: true,
      },
      orderBy: { startedAt: 'desc' },
    });
  }

  @Post(':courseId')
  async enroll(@Req() req: { user: { sub: string } }, @Param('courseId') courseId: string) {
    const course = await this.prisma.course.findUnique({ where: { id: courseId } });
    if (!course) {
      throw new NotFoundException('Course not found');
    }

    const enrollment = await this.prisma.enrollment.upsert({
      where: { userId_courseId: { userId: req.user.sub, courseId } },
      update: { status: EnrollStatus.ACTIVE },
      create: { userId: req.user.sub, courseId, status: EnrollStatus.ACTIVE },
    });

    await this.prisma.interaction.create({
      data: { userId: req.user.sub, courseId, event: InteractionEvent.ENROLL },
    });

    return enrollment;
  }

  @Post(':courseId/progress')
  async updateProgress(
    @Req() req: { user: { sub: string } },
    @Param('courseId') courseId: string,
    @Body() dto: ProgressDto,
  ) {
    const enrollment = await this.prisma.enrollment.findUnique({
      where: { userId_courseId: { userId: req.user.sub, courseId } },
    });
    if (!enrollment) {
      throw new NotFoundException('Enrollment not found');
    }

    const lesson = await this.prisma.lesson.findUnique({ where: { id: dto.lessonId } });
    if (!lesson || lesson.courseId !== courseId) {
      throw new NotFoundException('Lesson not found in course');
    }

    const ratio = lesson.durationS > 0 ? dto.secondsWatched / lesson.durationS : 1;
    const isCompleted = Boolean(dto.completed || ratio >= 0.9);

    await this.prisma.progress.upsert({
      where: {
        enrollmentId_lessonId: { enrollmentId: enrollment.id, lessonId: lesson.id },
      },
      update: {
        secondsWatched: Math.max(dto.secondsWatched, 0),
        completed: isCompleted,
        updatedAt: new Date(),
      },
      create: {
        enrollmentId: enrollment.id,
        lessonId: lesson.id,
        secondsWatched: Math.max(dto.secondsWatched, 0),
        completed: isCompleted,
      },
    });

    const totalLessons = await this.prisma.lesson.count({ where: { courseId } });
    const completedLessons = await this.prisma.progress.count({
      where: { enrollmentId: enrollment.id, completed: true },
    });
    const progressPct = totalLessons > 0 ? Math.round((completedLessons / totalLessons) * 100) : 0;

    if (isCompleted) {
      await this.prisma.interaction.create({
        data: {
          userId: req.user.sub,
          courseId,
          event: InteractionEvent.FINISH_LESSON,
          meta: { lessonId: lesson.id },
        },
      });
    }

    const updatedEnrollment = await this.prisma.enrollment.update({
      where: { id: enrollment.id },
      data: { progressPct },
    });

    return { enrollment: updatedEnrollment, lessonCompleted: isCompleted, progressPct };
  }

  @Post(':courseId/quiz')
  async submitQuiz(
    @Req() req: { user: { sub: string } },
    @Param('courseId') courseId: string,
    @Body() dto: SubmitQuizDto,
  ) {
    const quiz = await this.prisma.quiz.findUnique({ where: { id: dto.quizId } });
    if (!quiz || quiz.courseId !== courseId) {
      throw new NotFoundException('Quiz not found');
    }

    const items = Array.isArray(quiz.items)
      ? (quiz.items as Array<{ answerIndex: number }>)
      : [];
    const correctCount = items.reduce((acc, item, idx) => {
      return acc + (dto.answers[idx] === item.answerIndex ? 1 : 0);
    }, 0);

    const scorePct = items.length > 0 ? Math.round((correctCount / items.length) * 100) : 100;
    const passed = scorePct >= quiz.passPct;

    const attempt = await this.prisma.quizAttempt.create({
      data: {
        quizId: quiz.id,
        userId: req.user.sub,
        scorePct,
        passed,
        answers: dto.answers,
      },
    });

    if (passed) {
      await this.prisma.interaction.create({
        data: {
          userId: req.user.sub,
          courseId,
          event: InteractionEvent.QUIZ_PASS,
          meta: { quizId: quiz.id, scorePct },
        },
      });

      const enrollment = await this.prisma.enrollment.findUnique({
        where: { userId_courseId: { userId: req.user.sub, courseId } },
      });
      if (enrollment && enrollment.progressPct >= 90) {
        await this.prisma.enrollment.update({
          where: { id: enrollment.id },
          data: {
            status: EnrollStatus.COMPLETED,
            progressPct: 100,
            completedAt: new Date(),
          },
        });
      }
    }

    return attempt;
  }
}