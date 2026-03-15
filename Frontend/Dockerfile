# Use Node.js for React build
FROM node:20-alpine

# Set working directory
WORKDIR /app

# Copy package.json and install dependencies
COPY package.json package-lock.json* ./
RUN npm install

# Copy all frontend code
COPY . .

# Expose React app port
EXPOSE 3000

# Start React app
CMD ["npm", "start"]
