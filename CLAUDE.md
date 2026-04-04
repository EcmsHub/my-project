# Project Instructions

## Remotion Video Generation

When the user asks to create a video, generate a video, set up a video project, or anything related to programmatic video creation, use the Remotion framework.

### How to scaffold a new Remotion project

Run the following command to create a new Remotion video project:

```bash
npx create-video@latest
```

This is an interactive CLI that will prompt for a template and project name. Use it as follows:

- **Template selection**: Choose the template that best fits the user's request. Common choices:
  - "Blank" for a minimal starting point
  - "Hello World" for a simple animation example
  - "Next.js" if the user wants a SaaS video generation app
  - "React Three Fiber" if the user wants 3D graphics
  - "Still images" if the user only needs dynamic image generation
- **Project name**: Use a descriptive name based on what the user is building, or place it in the current directory if they want Remotion at the project root.

### After scaffolding

Once the project is created:

1. `cd` into the new project directory
2. Install dependencies with `npm install` (if not already done by the scaffolder)
3. Help the user customize their video composition in `src/` by editing the React components
4. To preview the video: `npx remotion preview`
5. To render the final video: `npx remotion render`

### Key Remotion concepts

- **Compositions**: Defined in `src/Root.tsx`, these declare video dimensions, FPS, and duration
- **Components**: Each video scene is a React component that receives a `frame` number via `useCurrentFrame()`
- **Sequences**: Use `<Sequence>` to arrange clips on a timeline
- **Assets**: Static files go in the `public/` directory

### When NOT to use Remotion

- If the user wants to edit an existing video file (suggest ffmpeg instead)
- If the user wants a simple GIF (suggest a lighter tool)
- If the user wants to record their screen (suggest OBS or similar)
