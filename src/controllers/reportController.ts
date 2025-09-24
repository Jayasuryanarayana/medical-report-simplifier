class ReportController {
    private simplificationService: SimplificationService;

    constructor(simplificationService: SimplificationService) {
        this.simplificationService = simplificationService;
    }

    public async processReport(req: Request, res: Response): Promise<void> {
        try {
            const reportData = req.body;
            const extractedTests = await this.simplificationService.extractTests(reportData);
            const normalizedTests = await this.simplificationService.normalizeTests(extractedTests);
            const summary = await this.simplificationService.generateSummary(normalizedTests);

            res.status(200).json({ summary });
        } catch (error) {
            res.status(500).json({ error: 'An error occurred while processing the report.' });
        }
    }
}

export default ReportController;