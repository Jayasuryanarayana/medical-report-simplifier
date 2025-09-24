import { Router } from 'express';
import ReportController from '../controllers/reportController';

const router = Router();
const reportController = new ReportController();

router.post('/process-report', reportController.processReport.bind(reportController));

export default function setRoutes(app) {
    app.use('/api/reports', router);
}